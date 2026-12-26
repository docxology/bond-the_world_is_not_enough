# API reference — the_world_is_not_enough (ELEKTRA)

The package lives under `src/the_world_is_not_enough/` and exposes six pure domain modules plus a thin BOND-API mission adapter:

| Module | Public surface |
| --- | --- |
| `pipeline_security` | Pipeline security graph, choke points, tamper interdiction (max-flow/min-cut, betweenness), discrete-event tamper simulation |
| `sub_defense` | Passive-sonar detection, least-risk evasion routing, bearing triangulation |
| `hostage_psychology` | Deterministic ODE hostage-psychology influence model |
| `power_grid` | DC power flow and cascading-failure blackout model |
| `negotiation_tactics` | Rubinstein bargaining under syndrome-driven patience |
| `sensor_fusion` | Kalman-filter tracking of the hijacked submarine |
| `mission` | Thin `MissionProvider` adapter (depends on `bond_api`; imported explicitly by discovery/phase scripts) |
| `figures` | Figure-generation helpers for the manuscript |

See [index.md](index.md) for the package/entry-point map and [../manuscript/README.md](../manuscript/README.md) for manuscript build instructions. The domain modules are importable without BOND-API; only `mission` requires the vendored contract.
