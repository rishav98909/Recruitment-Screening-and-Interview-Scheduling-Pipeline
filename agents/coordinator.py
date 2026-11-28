"""Run stages in dependency order and record each transition."""
from datetime import datetime, timezone
import json
from uuid import uuid4
from . import parser, matcher, ranker, reviewer, scheduler

STAGES = (parser, matcher, ranker, reviewer, scheduler)

async def run_stage(stage, state, kernel):
    if kernel is None:
        return stage.run(state)
    from semantic_kernel.functions import kernel_function

    @kernel_function(name="execute", description=stage.__doc__)
    def execute() -> str:
        return stage.run(state)

    name = stage.__name__.split(".")[-1]
    fn = kernel.add_function(plugin_name=name, function=execute)
    return str(await kernel.invoke(fn))

def append_event(state, log, agent, message):
    event = dict(run=state["run"], mode=state["mode"], agent=agent,
                 time=datetime.now(timezone.utc).isoformat(), result=message)
    with open(log, "a", encoding="utf-8") as stream:
        stream.write(json.dumps(event) + "\n")
    state["trace"].append(event)

async def run(case, log, *, use_kernel=True):
    from copy import deepcopy
    state = deepcopy(case)
    state.update(run=uuid4().hex, trace=[], appointments={},
                 mode="semantic-kernel" if use_kernel else "local")
    kernel = None
    if use_kernel:
        from semantic_kernel import Kernel
        kernel = Kernel()
    for stage in STAGES:
        name = stage.__name__.split(".")[-1]
        message = await run_stage(stage, state, kernel)
        append_event(state, log, name, message)
        if state.get("review_flags"):
            break
    return state
