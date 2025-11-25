import sys
import os
from src.core.orchestrator import Orchestrator
from rich.console import Console

def start_cli():
    console = Console()
    if len(sys.argv) < 2:
        console.print("[bold red]Usage: python main.py <path_to_codebase>[/bold red]")
        return

    path = sys.argv[1]
    if not os.path.exists(path):
        console.print(f"[bold red]Error: Path {path} does not exist.[/bold red]")
        return

    orchestrator = Orchestrator(path)
    orchestrator.run()
