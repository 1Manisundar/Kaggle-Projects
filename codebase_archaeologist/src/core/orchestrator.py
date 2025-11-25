from src.core.state import KnowledgeBase
from src.agents.explorer import ExplorerAgent
from src.agents.historian import HistorianAgent
from src.agents.architect import ArchitectAgent
from src.tools.visualizer import Visualizer
# from src.agents.critic import CriticAgent
from rich.console import Console

class Orchestrator:
    def __init__(self, base_path: str):
        self.base_path = base_path
        self.knowledge_base = KnowledgeBase()
        self.console = Console()

    def run(self):
        self.console.print(f"[bold green]Starting Codebase Archaeologist on {self.base_path}[/bold green]")
        
        # Initialize and run agents
        explorer = ExplorerAgent(self.knowledge_base)
        explorer.run(self.base_path)

        historian = HistorianAgent(self.knowledge_base)
        historian.run(self.base_path)

        architect = ArchitectAgent(self.knowledge_base)
        architect.run(self.base_path)

        visualizer = Visualizer(self.knowledge_base)
        visualizer.generate_graph(self.base_path)
        
        self.console.print("[bold green]Excavation Complete![/bold green]")
