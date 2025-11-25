from dataclasses import dataclass, field
from typing import List, Dict, Any
import networkx as nx

@dataclass
class Artifact:
    path: str
    type: str
    content: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class KnowledgeBase:
    graph: nx.DiGraph = field(default_factory=nx.DiGraph)
    artifacts: Dict[str, Artifact] = field(default_factory=dict)
    findings: List[str] = field(default_factory=list)

    def add_artifact(self, path: str, type: str):
        self.artifacts[path] = Artifact(path=path, type=type)
        self.graph.add_node(path, type=type)

    def add_dependency(self, source: str, target: str, type: str):
        self.graph.add_edge(source, target, type=type)
