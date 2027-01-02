from analytics_framework.workflows.explain import get_workflows, validate_workflow_catalog


def test_validate_workflow_catalog_empty_dict():
    assert validate_workflow_catalog({}) == ["No workflows found in catalog."]


def test_get_workflows_empty_dict():
    assert get_workflows({}) == {}


def test_validate_workflow_catalog_default_loads_catalog():
    assert validate_workflow_catalog() == []
    assert len(get_workflows()) > 0
