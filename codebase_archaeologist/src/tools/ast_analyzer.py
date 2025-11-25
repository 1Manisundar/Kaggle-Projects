import ast
from typing import List, Dict, Set, Any

class ASTAnalyzer:
    def parse(self, content: str) -> Dict[str, Any]:
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return {"imports": [], "definitions": [], "error": "SyntaxError"}

        analyzer = _AnalyzerVisitor()
        analyzer.visit(tree)
        return {
            "imports": list(analyzer.imports),
            "definitions": analyzer.definitions,
            "error": None
        }

class _AnalyzerVisitor(ast.NodeVisitor):
    def __init__(self):
        self.imports: Set[str] = set()
        self.definitions: List[str] = []

    def visit_Import(self, node):
        for alias in node.names:
            self.imports.add(alias.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        if node.module:
            self.imports.add(node.module)
        self.generic_visit(node)

    def visit_ClassDef(self, node):
        self.definitions.append(f"class:{node.name}")
        self.generic_visit(node)

    def visit_FunctionDef(self, node):
        self.definitions.append(f"def:{node.name}")
        self.generic_visit(node)
