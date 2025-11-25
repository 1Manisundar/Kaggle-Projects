from src.core.state import KnowledgeBase
from src.tools.git_analyzer import GitAnalyzer
from rich.console import Console

class HistorianAgent:
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.console = Console()

    def run(self, path: str):
        self.console.print(f"[bold yellow]Historian Agent analyzing history: {path}[/bold yellow]")
        
        analyzer = GitAnalyzer(path)
        if not analyzer.repo:
            self.console.print("  [red]No git repository found.[/red]")
            return

        # Hotspots
        hotspots = analyzer.get_hotspots()
        for spot in hotspots:
            file_path = spot["file"]
            count = spot["changes"]
            self.console.print(f"  [yellow]Hotspot found:[/yellow] {file_path} ({count} changes)")
            
            # Add to KB findings
            self.kb.findings.append(f"Hotspot: {file_path} has changed {count} times recently.")
            
            # Update artifact metadata if it exists
            # Note: file_path from git might be relative, need to match with KB keys
            # For now, just logging findings.

        # Recent Activity
        activity = analyzer.get_recent_activity()
        self.console.print(f"  [yellow]Analyzed {len(activity)} recent commits.[/yellow]")
