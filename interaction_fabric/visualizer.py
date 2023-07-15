from typing import Any, List, Dict

class WorkflowVisualizer:
    """
    Generates a textual diagram representation of workflows.
    """
    def __init__(self, workflow: Any):
        self.workflow = workflow

    def generate_diagram(self) -> str:
        nodes = self._extract_nodes()
        connections = self._extract_connections()
        return self._assemble_diagram(nodes, connections)

    def _extract_nodes(self) -> List[str]:
        # Assuming the workflow has a steps attribute
        return [step['name'] for step in getattr(self.workflow, 'steps', [])]

    def _extract_connections(self) -> List[str]:
        # Assuming each step contains 'next' references
        connections = []
        steps = getattr(self.workflow, 'steps', [])
        for step in steps:
            if 'next' in step and step['next']:
                connections.append(f"{step['name']} -> {step['next']}")
        return connections

    def _assemble_diagram(self, nodes: List[str], connections: List[str]) -> str:
        diagram = "Workflow Diagram:\n"
        diagram += "Nodes:\n"
        for node in nodes:
            diagram += f"  - {node}\n"
        diagram += "Connections:\n"
        for conn in connections:
            diagram += f"  - {conn}\n"
        return diagram
