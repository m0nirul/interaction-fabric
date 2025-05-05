'''
workflow.py
Defines multi-step workflows, including conditional logic and user prompt integration.
'''

from .core import Step, Context

class Workflow:
    """
    Handles the composition and execution of multi-step API workflows, supporting branching and user prompts.
    """
    def __init__(self, steps=None, start_step=None):
        self.steps = steps or {}
        self.start_step = start_step

    def add_step(self, step):
        """Add a step to the workflow."""
        self.steps[step.name] = step

    def set_start(self, step_name):
        self.start_step = step_name

    def run(self, initial_data=None):
        """
        Executes the workflow starting from the designated start step.

        Args:
            initial_data (dict): Initial context data.

        Returns:
            dict: Final context state after workflow execution.
        """
        context = Context(initial_data)
        current_name = self.start_step
        while current_name is not None:
            step = self.steps[current_name]
            result = step.execute(context)
            context.update(step.name, result)
            current_name = step.next_step
        return context.data
