import networkx as nx
import matplotlib.pyplot as plt
import os
from src.core.state import KnowledgeBase
from rich.console import Console

class Visualizer:
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.console = Console()

    def generate_graph(self, output_path: str):
        self.console.print(f"[bold cyan]The Cartographer is drawing the map...[/bold cyan]")
        
        if self.kb.graph.number_of_nodes() == 0:
            self.console.print("  [red]No nodes in graph to visualize.[/red]")
            return

        plt.figure(figsize=(12, 8))
        
        # Create a layout
        pos = nx.spring_layout(self.kb.graph, k=0.5, iterations=50)
        
        # Draw nodes
        nx.draw_networkx_nodes(self.kb.graph, pos, node_size=700, node_color="lightblue", alpha=0.8)
        
        # Draw edges
        nx.draw_networkx_edges(self.kb.graph, pos, width=1.0, alpha=0.5, arrowsize=20)
        
        # Draw labels (filenames only)
        labels = {node: os.path.basename(node) for node in self.kb.graph.nodes()}
        nx.draw_networkx_labels(self.kb.graph, pos, labels=labels, font_size=8)
        
        plt.title("Codebase Dependency Map")
        plt.axis("off")
        
        output_file = os.path.join(output_path, "codebase_map.png")
        try:
            plt.savefig(output_file, dpi=300, bbox_inches="tight")
            plt.close()
            self.console.print(f"  [green]Map saved to {output_file}[/green]")
        except Exception as e:
            self.console.print(f"  [red]Failed to save map: {e}[/red]")
