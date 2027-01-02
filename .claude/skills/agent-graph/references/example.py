from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

MAX_TRIES = 3


class State(TypedDict):
    task: str
    draft: str
    tries: int
    ok: bool
    approved: bool


def write(state: State) -> dict:
    # Replace with a model call.
    tries = state["tries"] + 1
    return {"draft": f"{state['task']} v{tries}", "tries": tries}


def check(state: State) -> dict:
    # Replace with a real test: a rule, a script or a separate reviewer.
    return {"ok": state["draft"].endswith("v2")}


def route(state: State) -> str:
    return "approve" if state["ok"] or state["tries"] >= MAX_TRIES else "write"


def approve(state: State) -> dict:
    # Stops here until a person answers.
    return {"approved": interrupt({"draft": state["draft"], "passed": state["ok"]})}


builder = StateGraph(State)
builder.add_node("write", write)
builder.add_node("check", check)
builder.add_node("approve", approve)
builder.add_edge(START, "write")
builder.add_edge("write", "check")
builder.add_conditional_edges("check", route, ["write", "approve"])
builder.add_edge("approve", END)
graph = builder.compile(checkpointer=InMemorySaver())

if __name__ == "__main__":
    config = {"configurable": {"thread_id": "demo"}}
    start = {"task": "Report", "draft": "", "tries": 0, "ok": False, "approved": False}
    print(graph.invoke(start, config)["__interrupt__"])
    print(graph.invoke(Command(resume=True), config))
