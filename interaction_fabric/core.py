'''
core.py
Fundamental classes and utilities for the interaction-fabric framework.
'''

class Step:
    """Represents a single step in an API workflow."""
    def __init__(self, name, action, next_step=None):
        self.name = name
        self.action = action
        self.next_step = next_step

    def execute(self, context):
        """
        Execute the step action with the given context.

        Args:
            context (dict): Current workflow state and data.

        Returns:
            Any: Result of the action function.
        """
        result = self.action(context)
        return result

class Context:
    """Manages the state and data throughout workflow execution."""
    def __init__(self, initial_data=None):
        self.data = initial_data or {}

    def update(self, key, value):
        self.data[key] = value

    def get(self, key, default=None):
        return self.data.get(key, default)
