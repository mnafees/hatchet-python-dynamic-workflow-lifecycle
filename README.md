# Dynamic Workflow Lifecycle

This example demonstrates the full lifecycle of a dynamically created Hatchet workflow with worker label affinity:

1. **Create** a workflow with a UUID appended to its name
2. **Set worker affinity** using labels so only matching workers pick up tasks
3. **Trigger** the workflow and retrieve its workflow ID
4. **Delete** the workflow when it is no longer needed

## Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [Poetry](https://python-poetry.org/docs/#installation)
- A running Hatchet instance

## Setup

1. Clone the repository:

```bash
git clone <repo-url>
cd hatchet-python-dynamic-workflow-lifecycle
```

2. Set the required environment variables:

```bash
export HATCHET_CLIENT_TOKEN=<your-token>
export WORKFLOW_UID=my-unique-id    # shared across all commands
```

> If you're self-hosting, you may also need `HATCHET_CLIENT_TLS_STRATEGY=none`.

3. Install dependencies:

```bash
poetry install
```

## Running the example

### 1. Start the worker

The worker registers a dynamically named workflow and advertises the label `team=my-team`.
Only workers with this label will pick up tasks from the workflow.

```bash
poetry run python src/worker.py
```

### 2. Trigger the workflow

In a separate terminal (with the same `WORKFLOW_UID`), trigger the workflow and print its ID and result:

```bash
poetry run python src/trigger.py
```

### 3. Delete the workflow

When you no longer need the workflow, delete it along with all its data:

```bash
poetry run python src/delete.py
```

## How it works

### Dynamic workflow name

A UID suffix is appended to the workflow name so each deployment can register a unique workflow.
The `WORKFLOW_UID` env var ensures all processes (worker, trigger, delete) reference the same workflow:

```python
uid = os.environ.get("WORKFLOW_UID") or str(uuid.uuid4())[:8]
workflow_name = f"dynamic-workflow-{uid}"
dynamic_workflow = hatchet.workflow(name=workflow_name, input_validator=MyInput)
```

### Worker label affinity

The task requires a worker with the label `team=my-team`:

```python
@dynamic_workflow.task(
    desired_worker_labels={
        "team": DesiredWorkerLabel(value="my-team", required=True),
    },
)
async def process(input, ctx):
    ...
```

The worker advertises this label at startup:

```python
worker = hatchet.worker(
    "labeled-worker",
    labels={"team": "my-team"},
    workflows=[dynamic_workflow],
)
```

### Getting the workflow ID

After the worker registers the workflow, retrieve the ID:

```python
workflow_id = dynamic_workflow.id
```

### Deleting the workflow

```python
dynamic_workflow.delete()
```

> **Warning:** This permanently deletes the workflow and all of its run data.
