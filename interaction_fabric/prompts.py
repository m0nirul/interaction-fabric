from typing import Any, Callable

class UserPrompt:
    def __init__(self, message: str, validator: Callable[[Any], bool] = None):
        self.message = message
        self.validator = validator

    def ask(self) -> Any:
        response = input(self.message + " ")
        if self.validator:
            while not self.validator(response):
                print("Invalid input. Please try again.")
                response = input(self.message + " ")
        return response
