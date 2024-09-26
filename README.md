# interaction-fabric

A Python framework for dynamically crafting and managing multi-step API workflows with conditional logic and user prompts.

## Features
- Visual and code-based workflow designer supporting conditional branching
- Real-time API chaining and data aggregation
- Built-in user prompt system allowing external data or decisions to modulate workflow execution

## Installation

```bash
pip install interaction-fabric
```

## Usage

### Creating a Workflow

```python
from interaction_fabric.workflow import Workflow
from interaction_fabric.api_client import APIClient
from interaction_fabric.prompts import UserPrompt

client = APIClient(base_url="https://api.example.com")

# Step functions
def step1(context):
    response = client.get("/resource", params={"id": context["input_id"]})
    return {"resource": response.json()}

step2_prompt = UserPrompt(
    message="Would you like to proceed to next step?",
    options=["yes", "no"]
)

def step2(context):
    if context["step2_prompt"] == "yes":
        return {"status": "proceed"}
    return {"status": "halt"}

workflow = Workflow()
workflow.add_step("fetch_resource", step1)
workflow.add_prompt("step2_prompt", step2_prompt)
workflow.add_step("decision", step2, condition=lambda ctx: True)

result = workflow.run({"input_id": 123})
print(result)
```

### Designing with Conditional Branching

```python
# Add a step with custom condition
workflow.add_step(
    "conditional_action",
    lambda ctx: {"action_taken": ctx["status"] == "proceed"},
    condition=lambda ctx: ctx["status"] == "proceed"
)
```

See more examples in the documentation.

## License

MIT
