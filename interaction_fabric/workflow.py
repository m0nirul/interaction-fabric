from interaction_fabric.prompts import Prompt

class WorkflowStep:
    def __init__(self, name, action, condition=None, branches=None):
        self.name = name
        self.action = action
        self.condition = condition  # Callable returning bool
        self.branches = branches or {}

    def execute(self, context):
        if self.condition:
            result = self.condition(context)
            branch = self.branches.get(result, None)
            if branch:
                return branch.execute(context)
        return self.action(context)

class Workflow:
    def __init__(self, steps):
        self.steps = steps
        self.context = {}

    def run(self):
        for step in self.steps:
            output = step.execute(self.context)
            self.context[step.name] = output

    def add_step(self, step):
        self.steps.append(step)

    def get_context(self):
        return self.context
