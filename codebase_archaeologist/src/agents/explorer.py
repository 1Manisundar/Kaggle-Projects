import os
from src.core.state import KnowledgeBase
from src.tools.ast_analyzer import ASTAnalyzer
from rich.console import Console

class ExplorerAgent:
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.analyzer = ASTAnalyzer()
        self.console = Console()

    def run(self, path: str):
        self.console.print(f"[bold blue]Explorer Agent scanning: {path}[/bold blue]")
        
        for root, _, files in os.walk(path):
            for file in files:
                if file.endswith(".py"):
                    full_path = os.path.join(root, file)
                    self._process_file(full_path)

    def _process_file(self, file_path: str):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            analysis = self.analyzer.parse(content)
            
            # Add artifact to KB
            self.kb.add_artifact(file_path, "python_file")
            self.kb.artifacts[file_path].metadata["definitions"] = analysis["definitions"]
            
            # Add dependencies
            for imp in analysis["imports"]:
                self.kb.add_dependency(file_path, imp, "imports")
                
            self.console.print(f"  [green]Analyzed:[/green] {os.path.basename(file_path)}")
            
        except Exception as e:
            self.console.print(f"  [red]Failed to analyze {file_path}: {e}[/red]")
