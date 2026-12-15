import pytest

from analytics_framework.workflows.explain import validate_workflow_catalog


@pytest.fixture
def sample_catalog() -> dict:
    return {
        "workflows": {
            "DJ_example": {
                "title": "a snazzy title",
                "category": "Test",
                "status": "implemented",
                "summary": "example catalog for testing",
                "benefit": "tests the validate_workflow_catalog function",
                "design_principle": "Tests are an important part of software design",
                "command": "pytest test_explain.py",
                "prerequisites": ["pytest installed"],
                "expected_output": ["tests will run"],
                "next_steps": [],
                "related_files": [
                    "analytics_framework/workflows/workflow_catalog.json"
                ],
                "tags": ["tests", "testing"],
            }
        }
    }


def test_validate_empty_workflows_passes() -> None:
    """Example: an empty workflows dict should return an error."""
    catalog = {"workflows": {}}
    errors = validate_workflow_catalog(catalog)
    assert errors == ["No workflows found in catalog."]


def test_validate_no_argument_passes() -> None:
    """Calling validate_workflow_catalog without an argument successfully validates"""
    assert validate_workflow_catalog() == []


def test_validate_valid_catalog_passes(sample_catalog: dict) -> None:
    """Pass a catalog dict with all required fields and assert no errors."""
    assert validate_workflow_catalog(sample_catalog) == []


def test_validate_missing_required_field_fails(sample_catalog: dict) -> None:
    """Remove one required field and assert an error is returned."""
    del sample_catalog["workflows"]["DJ_example"]["summary"]
    assert validate_workflow_catalog(sample_catalog) == [
        "DJ_example: missing 'summary'"
    ]


def test_validate_unknown_next_step_fails(sample_catalog: dict) -> None:
    """Reference a workflow in next_steps that does not exist in workflows."""
    sample_catalog["workflows"]["DJ_example"]["next_steps"] = ["unknown next step"]
    assert validate_workflow_catalog(sample_catalog) == [
        "DJ_example: next step 'unknown next step' is not documented"
    ]
