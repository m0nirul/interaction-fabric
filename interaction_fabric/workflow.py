from typing import List, Dict, Any, Optional

class WorkflowStep:
    def __init__(self, name: str, action: str, inputs: Optional[Dict[str, Any]] = None, next_steps: Optional[List[str]] = None, condition: Optional[str] = None):
        self.name = name
        self.action = action
        self.inputs = inputs or {}
        self.next_steps = next_steps or []
        self.condition = condition

class Workflow:
    def __init__(self, steps: Optional[List[WorkflowStep]] = None):
        self.steps = steps or []
        self.step_map = {step.name: step for step in self.steps}
    
    def add_step(self, step: WorkflowStep):
        self.steps.append(step)
        self.step_map[step.name] = step

    def get_next_steps(self, step_name: str, context: Dict[str, Any]) -> List[str]:
        step = self.step_map.get(step_name)
        if step and step.condition:
            # Placeholder for future condition evaluation
            # Evaluate condition based on context
            pass
        return step.next_steps if step else []
