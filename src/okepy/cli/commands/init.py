"""The ``okepy init`` command.

Scans an existing Python backend repository, detects its framework, dependencies,
tooling, and environment, and prints a ProjectProfile summary with maturity score
and recommendations.
"""

from __future__ import annotations

from pathlib import Path

import typer

from okepy.core.inspector import ProjectInspector
from okepy.utils.console import console


def init_cmd(
    target: Path = typer.Option(
        None,
        "--target",
        "-t",
        help="Target directory to inspect (defaults to current directory).",
    ),
    json_output: bool = typer.Option(
        False,
        "--json",
        "-j",
        help="Output project profile in machine-readable JSON format.",
    ),
) -> None:
    """Inspect an existing project and initialize okepy project profile."""
    root = target or Path.cwd()
    inspector = ProjectInspector(root)

    if not json_output:
        console.print("[dim]Scanning project...[/dim]\n")

    profile = inspector.inspect()

    if json_output:
        console.print(profile.to_json())
        return

    docker_icon = "[green]✓[/green]" if profile.docker else "[red]✗[/red]"

    console.print(f"[bold]Framework[/bold]       {profile.framework}")
    console.print(f"[bold]Python[/bold]          {profile.python_version}")
    console.print(f"[bold]Package manager[/bold] {profile.package_manager}")
    console.print(f"[bold]Database[/bold]        {profile.database}")
    console.print(f"[bold]Authentication[/bold]  {profile.authentication}")
    console.print(f"[bold]Tests[/bold]           {profile.testing_framework}")
    console.print(f"[bold]Docker[/bold]          {docker_icon}")
    console.print(f"[bold]CI[/bold]              {profile.ci_cd}")
    console.print()
    console.print(f"[bold]Project maturity:[/bold] [cyan]{profile.maturity_score}/100[/cyan]")
    console.print()

    if profile.recommendations:
        console.print("[bold]Recommendations:[/bold]")
        for rec in profile.recommendations:
            console.print(f"[yellow]{rec}[/yellow]")
