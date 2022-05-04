class PromptHandler:
    """
    Handles user prompts during workflow execution.
    Allows registration and triggering of prompts for dynamic user input.
    """
    def __init__(self):
        self._prompts = {}

    def register_prompt(self, name, prompt_func):
        """
        Register a prompt by name. prompt_func should return user input when called.
        """
        self._prompts[name] = prompt_func

    def trigger_prompt(self, name, *args, **kwargs):
        """
        Trigger the prompt with the specified name, passing args/kwargs to the handler.
        """
        prompt_func = self._prompts.get(name)
        if not prompt_func:
            raise ValueError(f"Prompt '{name}' not registered.")
        return prompt_func(*args, **kwargs)
