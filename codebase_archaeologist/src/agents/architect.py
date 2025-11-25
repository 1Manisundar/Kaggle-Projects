import os
import google.generativeai as genai
from src.core.state import KnowledgeBase
from rich.console import Console
from rich.markdown import Markdown

class ArchitectAgent:
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.console = Console()
        self.api_key = os.getenv("GEMINI_API_KEY")

    def run(self, path: str):
        self.console.print(f"[bold magenta]Architect Agent designing documentation...[/bold magenta]")
        
        if not self.api_key:
            self.console.print("  [red]GEMINI_API_KEY not found in .env. Skipping documentation generation.[/red]")
            return

        genai.configure(api_key=self.api_key)
        model = genai.GenerativeModel('gemini-flash-latest')

        # Construct context from KB
        context = "Analyze the following codebase information and generate a high-level architectural summary (README style).\n\n"
        
        # Add file list
        context += "Files:\n"
        for file_path, artifact in self.kb.artifacts.items():
            rel_path = os.path.relpath(file_path, path)
            context += f"- {rel_path} ({artifact.type})\n"
            if "definitions" in artifact.metadata:
                context += f"  Definitions: {', '.join(artifact.metadata['definitions'])}\n"

        # Add findings
        context += "\nFindings:\n"
        for finding in self.kb.findings:
            context += f"- {finding}\n"

        try:
            response = model.generate_content(context)
            self.console.print("\n[bold]Generated Documentation:[/bold]\n")
            self.console.print(Markdown(response.text))
            
            # Save to file
            output_path = os.path.join(path, "MUSEUM_GUIDE.md")
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(response.text)
            self.console.print(f"\n[green]Documentation saved to {output_path}[/green]")
            
        except Exception as e:
            self.console.print(f"  [red]Failed to generate documentation: {e}[/red]")
