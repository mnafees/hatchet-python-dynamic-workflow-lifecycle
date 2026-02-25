import os
import uuid

from pydantic import BaseModel

from hatchet_sdk import Context, Hatchet
from hatchet_sdk.labels import DesiredWorkerLabel

hatchet = Hatchet(debug=True)

# Set WORKFLOW_UID env var to share the same workflow name across processes.
# If unset, a random UID is generated (useful when starting the worker for the first time).
uid = os.environ.get("WORKFLOW_UID") or str(uuid.uuid4())[:8]
workflow_name = f"dynamic-workflow-{uid}"


class MyInput(BaseModel):
    data: str


dynamic_workflow = hatchet.workflow(name=workflow_name, input_validator=MyInput)


@dynamic_workflow.task(
    desired_worker_labels={
        "team": DesiredWorkerLabel(value="my-team", required=True),
    },
)
async def process(input: MyInput, ctx: Context) -> dict:
    return {
        "result": f"processed {input.data}",
        "worker": ctx.worker.id(),
        "labels": ctx.worker.labels(),
    }
