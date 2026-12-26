# the_world_is_not_enough — ELEKTRA

For the distribution version, checkout Python selection, dependency sources,
and citation records, see [package maintenance](docs/package-maintenance.md).

*The World Is Not Enough* (1999) · mission codename **ELEKTRA** · a BOND suite
film package.

## Mission model

```mermaid
flowchart TD
    accTitle: ELEKTRA implemented mission analyses
    accDescr: Pipeline, power grid, submarine sensors and hostage parameters feed Pipeline choke points and cascading power failures; Sonar-risk evasion and Kalman tracking; Hostage dynamics and bargaining analysis. The mission adapter returns infrastructure, evasion, tracking and negotiation metrics with provenance, then a debrief.
    I["Pipeline, power grid, submarine sensors and hostage parameters"]
    G0["Pipeline choke points and cascading power failures"]
    I --> G0
    G1["Sonar-risk evasion and Kalman tracking"]
    I --> G1
    G2["Hostage dynamics and bargaining analysis"]
    I --> G2
    O["mission.py: execute returns MissionOutcome<br/>Infrastructure, evasion, tracking and negotiation metrics and provenance"]
    G0 --> O
    G1 --> O
    G2 --> O
    O --> F["debrief: mission summary"]
```

The branches group implemented capabilities; they do not imply a runtime order.

**Source map:** [`pipeline_security.py`](src/the_world_is_not_enough/pipeline_security.py), [`power_grid.py`](src/the_world_is_not_enough/power_grid.py); [`sub_defense.py`](src/the_world_is_not_enough/sub_defense.py), [`sensor_fusion.py`](src/the_world_is_not_enough/sensor_fusion.py); [`hostage_psychology.py`](src/the_world_is_not_enough/hostage_psychology.py), [`negotiation_tactics.py`](src/the_world_is_not_enough/negotiation_tactics.py); [`mission.py`](src/the_world_is_not_enough/mission.py).

Deterministic special-agent mission software modeling six operational pillars
drawn from the film:

1. **Oil-pipeline security graph** — choke points and tamper interdiction.
   Edmonds–Karp max-flow/min-cut, Brandes edge-betweenness, capacity
   utilization, and a deterministic discrete-event tamper simulation.
2. **Nuclear-submarine defense** — evasion and detection. A passive-sonar
   equation with a normal-CDF detection link, least-risk Dijkstra evasion
   routing over the detection field, and bearing-only triangulation.
3. **Stockholm-syndrome influence model** — hostage psychology dynamics. A
   four-state ODE system (fear, gratitude, identification, threat) integrated
   with a fixed-step RK4 scheme that reproduces the onset of the syndrome.
4. **Energy infrastructure** — DC power flow and cascading-failure blackout.
   A linearized load-flow solve and a deterministic outage cascade show how a
   single interconnector cut islands a whole load area.
5. **Hostage negotiation** — Rubinstein alternating-offer bargaining under
   syndrome-driven patience. The syndrome raises the captor's reservation
   value and can push the negotiation to stalemate.
6. **Sensor fusion** — a constant-velocity linear Kalman filter that tracks
   the hijacked submarine from noisy position fixes, cutting position RMSE
   well below the raw-measurement level.

The pillars are not six unrelated exercises. The grid model supplies the
sabotage force multiplier behind the pipeline pillar, the bargaining model
consumes the syndrome state produced by the psychology model, and the Kalman
filter re-acquires the hull that the evasion router hid.

All results are real, deterministic model outputs produced under a single fixed
seed (`1999`); no metric in the manuscript is hand-authored.

## Film → software mapping

| In the film | In this package |
| --- | --- |
| Elektra King's Caspian pipeline is targeted for sabotage | `pipeline_security` — where a cut costs the most throughput |
| A single cut cripples the corridor and the city behind it | `power_grid` — the cascade that turns one outage into a regional blackout |
| The nuclear submarine *King William* is hijacked and hides | `sub_defense` — the acoustic field and the least-exposure route through it |
| The hull must be re-found before the weapon is used | `sensor_fusion` — the Kalman track that makes an intercept solvable |
| A captor manipulates a hostage's judgment | `hostage_psychology` — when the emotional bond forms, and how strongly |
| That bond changes what the captor will accept | `negotiation_tactics` — the syndrome moving the reservation value |

## Features

- Pure, infrastructure-free domain core (`src/the_world_is_not_enough/`),
  importable *without* BOND-API.
- A thin `mission.py` adapter implementing the **frozen `bond_api`
  `MissionProvider` protocol** (brief → recon → plan → execute → debrief), with
  domain capabilities registered in a `bond_api` `GadgetRegistry`.
- Thin per-phase CLIs (`scripts/brief.py` … `scripts/debrief.py`) emitting
  canonical BOND-API JSON, plus figure and manuscript-variable scripts.
- Four deterministic concept figures and a token-hydrated manuscript
  (metrics flow through `manuscript_variables.py`, never authored) with a
  strict resolver that refuses to render an unresolved or non-finite token.
- Shared provenance persistence via
  `bond_utilities.mission_io.record_provenance_outcome` (deterministic mission
  epoch).
- ≥90% line+branch coverage on `src/`, zero mocks, ruff + mypy clean.

## Setup

```bash
# from this package directory
uv sync --extra dev
```

`bond-api` (Layer 1, frozen protocol) and `bond-utilities` (Layer 0) ship
inside this repository as recorded copies under `vendor/`, and `uv sync`
installs both from there: neither package is on PyPI, and no suite tree needs
to be present. `PROVENANCE.json` records the upstream commit and byte digests
of each copy; `uv run python scripts/vendor.py --check` re-verifies them
offline. Until 2026-11-04 `[tool.uv.sources]` pointed at sibling checkouts
(`../bond-api`, `../bond-utilities` — relative paths, not the absolute ones an
earlier revision of this paragraph claimed), which made a sibling-free clone
unsyncable.

## Usage

```bash
# Mission lifecycle (thin CLIs over the provider)
uv run python scripts/brief.py
uv run python scripts/recon.py
uv run python scripts/plan.py
uv run python scripts/execute.py        # writes output/data/elektra_mission.json
uv run python scripts/debrief.py

# Deterministic figures -> output/figures/
uv run python scripts/generate_figures.py

# Manuscript variable hydration -> output/data + output/manuscript/
uv run python scripts/z_generate_manuscript_variables.py
```

Programmatic mission execution:

```python
from bond_api.discovery import load_provider

provider = load_provider("the_world_is_not_enough", search_paths=["src"])
print(provider.brief())
```

## Package structure

Every module in `src/the_world_is_not_enough/`, one line each:

| Module | Computes |
| --- | --- |
| `pipeline_security.py` | Capacitated flow network of the Caspian trunk: Edmonds–Karp max flow, min-cut recovery, Brandes edge-betweenness, utilization, sensor coverage, and a seeded discrete-event tamper simulation. Pure. |
| `sub_defense.py` | Passive-sonar equation and normal-CDF detection link, the combined risk field, Dijkstra least-exposure evasion routing against a line-of-sight baseline, and bearing triangulation. Pure. |
| `hostage_psychology.py` | Four-state bounded Stockholm-syndrome ODE (fear, gratitude, identification, decaying threat) integrated with fixed-step RK4; onset day, peak, final syndrome, influence ratio. Pure. |
| `power_grid.py` | Linearized DC load flow over a two-area corridor and a deterministic sequential cascading-failure blackout; lost load and blackout fraction. Pure. |
| `negotiation_tactics.py` | Rubinstein alternating-offer equilibrium, the syndrome→captor-patience mapping, and a concession model resolving to settlement, deadline lapse, or stalemate. Pure. |
| `sensor_fusion.py` | Constant-velocity linear Kalman filter over seeded noisy position fixes; RMSE against the raw-measurement baseline, final error, convergence. Pure. |
| `figures.py` | The four deterministic concept figures, rendered headless (`Agg`), no timestamps. |
| `manuscript_variables.py` | `{{TOKEN}}` hydration: reads `docs/manuscript/config.yaml`, runs the models, formats `CONFIG_*` and `RESULT_*` tokens, and refuses blank or non-finite values. No token reads a clock — `MANUSCRIPT_EDITION_STAMP` comes from the committed `paper.date`, so regenerating `output/` twice is byte-identical (enforced by `TestRegenerationDeterminism`). |
| `mission.py` | The BOND-API adapter — `MissionProvider` plus the `GADGETS` registry. The only module importing `bond_api`. |

```
scripts/     # thin per-phase CLIs + figure and token generators
tests/       # zero-mock real-data tests, one module per pillar
docs/manuscript/  # token-hydrated manuscript + config.yaml (the experiment block)
docs/        # architecture, testing philosophy, agent instructions
```

## MissionProvider surface

`src/the_world_is_not_enough/mission.py` exposes the **frozen** `bond_api`
protocol. `bond-cli`, the coordinator reconcile, and the orchestrator consume
this shape across every package in the suite, so it does not change:

| Member | Shape |
| --- | --- |
| `MissionProvider.brief()` | → `MissionBrief` (codename `ELEKTRA`, 4 objectives, 6 assets, 3 constraints) |
| `MissionProvider.recon(request)` | → `ReconReport` (goal + one measured finding per pillar) |
| `MissionProvider.plan(brief)` | → `MissionPlan` (8 steps, one or two per pillar) |
| `MissionProvider.execute(plan)` | → `MissionOutcome` (measured results + `Provenance(seed=1999, wall_time_s=0.0, input_hash)`) |
| `MissionProvider.debrief(outcome)` | → `Debrief` (6 lessons derived from the measured outcome) |
| `GADGETS` | module-level `GadgetRegistry` with 8 callables under the film slug |
| `mission_input_hash(plan)` | stable SHA-256 over the canonical plan form |

Depth is added inside the package — more steps, more result keys, more
gadgets — never as a protocol change.

## Testing

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run ruff check src/ scripts/ tests/ && uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
```

The enforced floor is **90% line + branch on `src/`**, with zero mocks and
zero skips. The achieved figure and live test count are recorded in
[`docs/_generated/COUNTS.md`](docs/_generated/COUNTS.md), regenerated from a
real run — this README deliberately does not quote a percentage that would go
stale.

## Documentation

Start with [`docs/README.md`](docs/README.md) for the documentation index.

## The BOND suite

This is a film package in the local-only PROJECT BOND suite; the other film
packages sit beside this directory (`../bond-*`). The suite tree
stays local; this package's only remote is its GitHub publish mirror
(`origin`). Scope is exactly this package directory. See
`TODO.md` for the open work, the accepted limitations, and the gates.

## Repository standard

- License: see `LICENSE`.
