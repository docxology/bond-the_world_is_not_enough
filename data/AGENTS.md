# data/ — agent rules

This directory holds declarative validation overlays (`claim_ledger.yaml`).
Keep registered claim values consistent with the live model outputs (recompute
on model changes). Reusable datasets belong in the domain modules or in
`manuscript/config.yaml`, not duplicated here.

The full [experiment plan](experiment_plan.yaml) and [domain profile](domain_profile.yaml)
retain the declared scenarios, gates, metrics and artifact names. The root
overlays present the same review contract to Template. The software check
uses the existing coverage floor. It does not score the simulated mission.
