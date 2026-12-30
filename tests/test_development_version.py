"""Development metadata and release boundaries for the local package."""

import json
import tomllib
from pathlib import Path

import yaml

from the_world_is_not_enough import __version__, mission

ROOT = Path(__file__).resolve().parents[1]


def test_development_version() -> None:
    package = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))[
        "project"
    ]
    version = package["version"]
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    own = [p for p in lock["package"] if p["name"] == package["name"].replace("_", "-")]
    assert len(own) == 1 and own[0]["version"] == version
    assert version == __version__ == mission.PACKAGE_VERSION
    for name in ("codemeta.json", ".zenodo.json"):
        assert (
            json.loads((ROOT / name).read_text(encoding="utf-8"))["version"] == version
        )
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["version"] == version
    config = yaml.safe_load(
        (ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    )
    assert (
        config["paper"]["version"]
        == config["publication"]["intended_version"]
        == version
    )
    if (
        f"## [{version}] (planned)"
        in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()
    ):
        assert config["publication"]["release_status"] == "unreleased"
        assert "date-released" not in citation


def test_review_metadata_retains_declared_inputs() -> None:
    def read(name: str) -> dict:
        return yaml.safe_load((ROOT / name).read_text(encoding="utf-8"))

    prior = read("data/domain_profile.yaml")
    profile = read("domain_profile.yaml")
    assert profile["domain"] == prior["mission"]["package"]
    assert profile["source_policy"].splitlines() == prior["source_policy"]
    assert profile["artifact_expectations"] == [
        path for group in prior["artifact_expectations"].values() for path in group
    ]
    for key in ("benchmark_rubric", "review_gates"):
        assert profile[key] == prior[key]
    assert profile["benchmark_rubric"]["coverage_fail_under"] == 90
    declared = read("data/experiment_plan.yaml")["experiment"]
    plan = read("experiment_plan.yaml")
    assert declared["primary_metric"] in plan["protocol"]
    assert plan["ablations"] == declared["ablation"]
    assert plan["baselines"] == [declared["baseline"]]
    text = (ROOT / "docs/manuscript/03_results.md").read_text(encoding="utf-8")
    assert len(plan["expected_figures"]) == 4
    assert all("{#" + label + "}" in text for label in plan["expected_figures"])
