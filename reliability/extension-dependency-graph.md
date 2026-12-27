# Which Muse 2 extensions are ready after an overnight restart?

A campaign has two approved endings for the same opening. A third shot extends one of those endings. After restarting the scheduler, it is tempting to enqueue every row that has no task ID yet.

[Muse 2 extensions on Deftrouter](https://deftrouter.com/help#video-options) can refer to a previous completed Muse video through `previous_job_id`. Model the dependency first. This offline example assumes every parent belongs to the same authorized key and uses Muse 2. Synthetic labels stand in for private records.

```python
from graphlib import TopologicalSorter, CycleError

def ready(parents, state):
    if set(state) != set(parents):
        raise ValueError("state coverage")
    graph = {}
    for shot, parent in parents.items():
        if parent is not None and parent not in parents:
            raise ValueError("missing parent")
        graph[shot] = () if parent is None else (parent,)
    order = list(TopologicalSorter(graph).static_order())
    return sorted(s for s in order
                  if state[s] == "approved"
                  and (parents[s] is None or state[parents[s]] == "completed"))

links = {"intro": None, "blue": "intro", "gold": "intro", "detail": "blue"}
state = {"intro": "completed", "blue": "in_progress", "gold": "approved", "detail": "approved"}
assert ready(links, state) == ["gold"]
print("first pass", *ready(links, state))
state["blue"] = "completed"
print("second pass", *ready(links, state))
assert ready(links, state) == ["detail", "gold"]
try:
    ready({**links, "intro": "detail"}, state)
except CycleError:
    print("cycle blocked")
else:
    raise AssertionError("expected a cycle")
```

```text
first pass gold
second pass detail gold
cycle blocked
```

The second pass still includes gold because planning does not mark work as dispatched. Use an atomic claim before dispatching it. `approved` is local state.

Before using any selected parent, confirm eligibility and quote the new segment. Save the resulting segment and its parent relationship so an editor can assemble the entire sequence. This example requires Python 3.9 or newer.
