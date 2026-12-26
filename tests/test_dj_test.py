from pathlib import Path
import tomllib

from analytics_framework.workflows.explain import get_workflow, validate_workflow_catalog

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_dj_test_task_depends_on_dj_package():
    pixi_config = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = pixi_config["tasks"]
    assert "DJ_test" in tasks

    dj_test = tasks["DJ_test"]
    assert dj_test["cmd"] == "pytest"
    depends_on = dj_test["depends-on"]
    if isinstance(depends_on, str):
        assert depends_on == "DJ_package"
    else:
        assert "DJ_package" in depends_on


def test_dj_test_documented_and_catalog_valid():
    assert validate_workflow_catalog() == []
    workflow = get_workflow("DJ_test")
    assert workflow["command"] == "pixi run DJ_test"


def test_ci_and_contributor_docs_use_dj_test():
    ci_workflow = (REPO_ROOT / ".github" / "workflows" / "CI.yml").read_text(encoding="utf-8")
    contributing = (REPO_ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")

    assert "pixi run DJ_test" in ci_workflow
    assert "pixi run pytest" not in ci_workflow
    assert "pixi run DJ_test" in contributing
    assert "pixi run DJ_test" in readme
