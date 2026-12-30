# Versioning and releases

`bond-the_world_is_not_enough` uses calendar versions (`YYYY.MM.DD[.N]`) for new development.
The current version is `2026.12.30`. Keep the package, runtime, manuscript,
citation and catalog versions aligned with the planned changelog heading.
On release, add the actual date to that heading and the citation. The
original manuscript date remains the edition stamp, separate from release
dates. Preserve earlier release notes and dependency pins.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
