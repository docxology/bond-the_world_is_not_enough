"""Write or check the package module index without importing dependencies."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = Path("src/the_world_is_not_enough")
INDEX = ROOT / "docs/api/index.md"

# Preserve the reading order and titles of the existing guide. Only modules
# present on disk get rows. New modules appear in filename order at the end.
TITLES = {
    "__init__": "Package exports",
    "pipeline_security": "Pipeline security",
    "sub_defense": "Submarine defense",
    "hostage_psychology": "Hostage psychology",
    "power_grid": "Power grid",
    "negotiation_tactics": "Negotiation tactics",
    "sensor_fusion": "Sensor fusion",
    "mission": "Mission adapter",
    "manuscript_variables": "Manuscript variables",
    "figures": "Figures",
}


def render_index() -> str:
    """List the initializer and public Python modules in the package."""
    modules = {
        path.stem
        for path in (ROOT / PACKAGE).glob("*.py")
        if path.is_file() and (path.stem == "__init__" or not path.stem.startswith("_"))
    }
    if "__init__" not in modules:
        raise FileNotFoundError(PACKAGE / "__init__.py")
    names = [name for name in TITLES if name in modules]
    names.extend(sorted(modules.difference(TITLES)))
    lines = [
        f"# API index — {PACKAGE.name}",
        "",
        "| Surface | Location |",
        "| --- | --- |",
    ]
    for name in names:
        title = TITLES.get(name, name.replace("_", " ").capitalize())
        lines.append(f"| {title} | `{PACKAGE.as_posix()}/{name}.py` |")
    return "\n".join(lines) + "\n"


def main() -> int:
    """Write the index on request or check its exact bytes without writing."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="check for drift")
    mode.add_argument("--write", action="store_true", help="regenerate the index")
    args = parser.parse_args()
    expected = render_index().encode("utf-8")
    if args.write:
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        INDEX.write_bytes(expected)
    elif not INDEX.is_file() or INDEX.read_bytes() != expected:
        print(
            "Stale or missing index. Run python scripts/build_api_docs.py --write",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
