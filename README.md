# interaction-fabric

A Python framework for dynamically crafting and managing multi-step API workflows with conditional logic and user prompts. Streamline complex, adaptive API-driven processes for automation, forms, or digital assistants.

## Features
- Visual and code-based workflow designer with conditional branching
- Real-time API chaining and data aggregation
- Built-in user prompt system for interactive workflows

## Installation

Clone the repository:

	git clone https://github.com/your-org/interaction-fabric.git
	cd interaction-fabric

Install dependencies (recommended using a virtual environment):

	python3 -m venv venv
	source venv/bin/activate
	pip install -r requirements.txt

Or install as a package:

	pip install .

## Usage

Create a workflow script (example_workflow.py):

```python
from interaction_fabric.core import Workflow, Step, APICallStep, UserPromptStep

workflow = Workflow(steps=[
	APICallStep(api_url='https://api.example.com/data', output_key='step1_data'),
	UserPromptStep(prompt='Should we proceed?', output_key='decision'),
	Step(
		condition=lambda ctx: ctx['decision'] == 'yes',
		steps=[APICallStep(api_url='https://api.example.com/next', output_key='step2_data')]
	)
])

result = workflow.run()
print(result)
```

Run the workflow:

	python example_workflow.py

## Project Structure
- `interaction_fabric/` – Core modules and workflow engine
- `requirements.txt` – Python dependencies
- `setup.py` and `pyproject.toml` – Packaging/configuration

## License
MIT License