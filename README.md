# interaction-fabric

A Python framework for dynamically crafting and managing multi-step API workflows with conditional logic and user prompts.

## Features
- Visual and code-based workflow designer supporting conditional branching
- Real-time API chaining and data aggregation
- Built-in user prompt system allowing external data or decisions to modulate workflow execution

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from interaction_fabric.workflow import Workflow
from interaction_fabric.api_client import APIClient
from interaction_fabric.prompts import UserPrompt

api_client = APIClient()

workflow = Workflow([
    {
        'step': 'get_user',
        'action': lambda ctx: api_client.get('/users', params={'id': ctx['user_id']}),
        'next': lambda result, ctx: 'ask_continue' if result['active'] else 'end',
    },
    {
        'step': 'ask_continue',
        'action': lambda ctx: UserPrompt.ask('Continue with workflow?'),
        'next': lambda result, ctx: 'process_data' if result else 'end',
    },
    {
        'step': 'process_data',
        'action': lambda ctx: api_client.post('/process', json=ctx['user_data']),
        'next': 'end',
    },
    {
        'step': 'end',
        'action': lambda ctx: print('Workflow ended'),
    }
])

workflow.run({'user_id': 42})
```

## Workflow Designer (Visual)
To launch the visual workflow designer:

```python
from interaction_fabric.visualizer import launch_designer

launch_designer()
```

You can drag and drop steps, define conditional branches, and preview real-time execution.

## Documentation
- [API Reference](docs/api.md)
- [Workflow Patterns](docs/patterns.md)
- [Extending Prompts](docs/prompts.md)

## Contributing
Feel free to open issues or submit PRs for bugs, features, or improvements.
