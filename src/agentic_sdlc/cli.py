"""CLI entry point for agentic-sdlc."""

from pathlib import Path

import typer

from agentic_sdlc.orchestrator import Orchestrator, OrchestratorConfig

app = typer.Typer(help="Agentic SDLC - Autonomous software development pipeline")


@app.command()
def init(
    project_name: str = typer.Argument(..., help="Name of the project to initialize"),
    path: Path | None = None,
) -> None:
    """Initialize a new project with agentic-sdlc scaffolding."""
    target = (path or Path.cwd()) / project_name
    Orchestrator().init_project(target, project_name)
    typer.echo(f"✓ Initialized agentic-sdlc project: {target}")


@app.command()
def run(
    issue: int | None = typer.Option(None, help="Issue number to process"),
    all_ready: bool = typer.Option(False, "--all", help="Process all ready-for-agent issues"),
    hitl: bool = typer.Option(False, "--hitl", help="Enable human-in-the-loop gates"),
    skip_optimize: bool = typer.Option(False, "--skip-optimize", help="Skip autoresearch phase"),
    skip_validate: bool = typer.Option(False, "--skip-validate", help="Skip validation phase"),
    max_retries: int = typer.Option(3, help="Max retries per phase"),
) -> None:
    """Run the agentic SDLC pipeline."""
    config = OrchestratorConfig(
        hitl_mode=hitl,
        skip_optimize=skip_optimize,
        skip_validate=skip_validate,
        max_retries=max_retries,
    )
    orch = Orchestrator(config)

    if issue:
        orch.process_issue(issue)
    elif all_ready:
        orch.process_all_ready()
    else:
        typer.echo("Error: Provide --issue <n> or --all")
        raise typer.Exit(1)


@app.command()
def status() -> None:
    """Show current pipeline status."""
    orch = Orchestrator()
    state = orch.load_state()
    if not state:
        typer.echo("No active pipeline state found.")
        return

    for issue_id, data in state.items():
        typer.echo(f"Issue {issue_id}: {data['status']} (phase: {data.get('phase', 'N/A')})")


def main() -> None:
    app()


if __name__ == "__main__":
    main()
