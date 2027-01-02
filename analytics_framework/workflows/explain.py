import json
from pathlib import Path

from rich.panel import Panel
from rich.table import Table

from analytics_framework import PACKAGE_LOC

CATALOG_PATH = PACKAGE_LOC / "workflows" / "workflow_catalog.json"


class WorkflowCatalogError(Exception):
    """Raised when workflow explanation metadata is missing or invalid."""


def load_workflow_catalog(path: Path = CATALOG_PATH) -> dict:
    """Load the workflow explanation catalog."""
    try:
        with path.open(encoding="utf-8") as catalog_file:
            return json.load(catalog_file)
    except FileNotFoundError as error:
        raise WorkflowCatalogError(f"Workflow catalog not found: {path}") from error
    except json.JSONDecodeError as error:
        raise WorkflowCatalogError(f"Workflow catalog is not valid JSON: {error}") from error


def get_workflows(catalog: dict | None = None) -> dict:
    """Return workflow metadata keyed by workflow name."""
    if catalog is None:
        catalog = load_workflow_catalog()
    return catalog.get("workflows", {})


def list_workflow_names(catalog: dict | None = None) -> list[str]:
    """Return workflow names in stable alphabetical order."""
    return sorted(get_workflows(catalog))


def get_workflow(workflow_name: str, catalog: dict | None = None) -> dict:
    """Return metadata for one workflow."""
    workflows = get_workflows(catalog)
    try:
        return workflows[workflow_name]
    except KeyError as error:
        raise WorkflowCatalogError(f"Unknown workflow: {workflow_name}") from error


def filter_workflows_by_category(category: str, catalog: dict | None = None) -> dict:
    """Return workflows matching a category, case-insensitively."""
    workflows = get_workflows(catalog)
    category_lower = category.lower()
    return {
        name: workflow
        for name, workflow in workflows.items()
        if workflow.get("category", "").lower() == category_lower
    }


def validate_workflow_catalog(catalog: dict | None = None) -> list[str]:
    """Return validation errors for the workflow catalog."""
    if catalog is None:
        catalog = load_workflow_catalog()
    workflows = get_workflows(catalog)
    required_fields = [
        "title",
        "category",
        "status",
        "summary",
        "benefit",
        "design_principle",
        "command",
        "prerequisites",
        "expected_output",
        "next_steps",
        "related_files",
        "tags",
    ]
    errors = []

    if not workflows:
        return ["No workflows found in catalog."]

    for name, workflow in workflows.items():
        for field in required_fields:
            if field not in workflow:
                errors.append(f"{name}: missing '{field}'")
        for next_step in workflow.get("next_steps", []):
            if next_step not in workflows:
                errors.append(f"{name}: next step '{next_step}' is not documented")

    return errors


def list_to_text(items: list[str], empty_text: str = "None documented") -> str:
    """Format a list for terminal display."""
    if not items:
        return empty_text
    return "\n".join(f"- {item}" for item in items)


def common_errors_to_text(errors: list[dict]) -> str:
    """Format common workflow errors for terminal display."""
    if not errors:
        return "None documented"
    return "\n".join(
        f"- {error.get('message', 'Unknown error')}: {error.get('fix', 'No fix documented')}"
        for error in errors
    )


def workflow_overview_panel() -> Panel:
    """Build the default DataJourney explain overview panel."""
    workflow_count = len(get_workflows())
    return Panel.fit(
        "\n".join([
            "[bold]DataJourney helps you move from raw data to AI-powered data products.[/bold]",
            "",
            f"Documented workflows: [bold cyan]{workflow_count}[/bold cyan]",
            "",
            "Start with:",
            "  datajourney explain DJ_RAG_without_memory",
            "  datajourney explain --category RAG",
            "  datajourney explain --list",
        ]),
        title="DataJourney Explain",
        border_style="cyan",
    )


def workflow_table(workflows: dict | None = None) -> Table:
    """Build a compact workflow guide table."""
    workflows = workflows or get_workflows()
    table = Table(title="DataJourney Workflow Guide", show_lines=True, header_style="bold magenta")
    table.add_column("Workflow", style="bold cyan", no_wrap=True)
    table.add_column("Category", style="green")
    table.add_column("Design Principle")
    table.add_column("Run")

    for name in sorted(workflows):
        workflow = workflows[name]
        table.add_row(
            name,
            workflow.get("category", ""),
            workflow.get("design_principle", ""),
            workflow.get("command", ""),
        )
    return table


def workflow_detail_panel(workflow_name: str) -> Panel:
    """Build a detailed terminal panel for one workflow."""
    workflow = get_workflow(workflow_name)
    body = "\n\n".join([
        f"[bold]{workflow.get('summary', '')}[/bold]",
        f"[bold cyan]Why it matters[/bold cyan]\n{workflow.get('benefit', '')}",
        f"[bold cyan]Design principle[/bold cyan]\n{workflow.get('design_principle', '')}",
        f"[bold cyan]Run[/bold cyan]\n{workflow.get('command', '')}",
        f"[bold cyan]Prerequisites[/bold cyan]\n{list_to_text(workflow.get('prerequisites', []))}",
        f"[bold cyan]Inputs[/bold cyan]\n{list_to_text(workflow.get('inputs', []))}",
        f"[bold cyan]Expected output[/bold cyan]\n{list_to_text(workflow.get('expected_output', []))}",
        f"[bold cyan]Common errors[/bold cyan]\n{common_errors_to_text(workflow.get('common_errors', []))}",
        f"[bold cyan]Next steps[/bold cyan]\n{list_to_text(workflow.get('next_steps', []))}",
        f"[bold cyan]Related files[/bold cyan]\n{list_to_text(workflow.get('related_files', []))}",
    ])
    return Panel(
        body,
        title=f"{workflow_name}: {workflow.get('title', '')}",
        subtitle=f"{workflow.get('category', '')} | {workflow.get('status', '')}",
        border_style="cyan",
    )
