# Manuscript Status

- **Project:** bond-the_world_is_not_enough
- **Manuscript title:** The World Is Not Enough: ELEKTRA — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `config.yaml.example`, `preamble.md`, `references.bib`, `layer_contract.yaml` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/the_world_is_not_enough/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** `HEAD 8474ae621a016aff47657bbe3d881e11e71d1c55` (`git rev-parse HEAD` when this file was written).
- **Publication decision / evidence boundary:** `config.yaml` records the journal label `BOND Mission Software Series` (2026); it carries no DOI or repository record. Nothing beyond that is claimed here.
