---
name: agent-graph
description: 'Design agent work as a graph of steps, branches and loops, and build it with LangGraph if code is wanted. Use for "graph engineering", "LangGraph", "agent workflow", "map this process as steps", "workflow d''agents", "graphe d''agents", "étapes, branches et boucles".'
---

# Agent graph

First check that a graph is needed. One prompt or a plain script is better when the steps never branch, loop or wait for a person.

## Design

1. List the steps. Each has one job, a defined input and a defined output.
2. Define the shared state: only the fields that a later step reads.
3. Draw the edges. For each branch, write the condition as a test on the state.
4. Give every loop an exit test and a maximum number of tries. Say what happens at the maximum.
5. Put a human approval before any step that sends, pays, deletes or publishes.
6. Use plain code for rules and calculations, and a model only where judgement is needed.

Show the design as a Mermaid flowchart and get agreement before writing code.

## Build

Read `references/example.py`: a loop with a limit, a branch and a human approval. It was run with LangGraph 1.3.6. Check the current documentation if the installed version differs.

- Add `langgraph` to the project's own dependencies, and pin it.
- `InMemorySaver` loses its data when the program stops. Use a database checkpointer for real approvals.
- After an interrupt, the node runs again from its start. Put side effects after the interrupt, or in the next node.
- Reuse the same `thread_id` to resume a run.

## Check

Run every branch, the loop limit, a failing step and a rejected approval. Report which paths were run.
