# Share six polling slots between three video editors

One editor has a queue of a hundred jobs. Another is waiting for a single hero shot. Sorting every request by arrival time lets the large project occupy the entire polling worker.

In this offline simulation, synthetic project queues compete for six local GET slots. Deftrouter recommends [checking pending video tasks](https://deftrouter.com/help#poll) at ten-second intervals. Each task below is already due. New arrivals and future deadlines belong in a separate queue.

```python
from collections import deque

def schedule(per_project, slots):
    ring = deque((owner, deque(items)) for owner, items in per_project.items())
    seen = set()
    selected = []
    while ring and len(selected) < slots:
        owner, jobs = ring.popleft()
        while jobs:
            job = jobs.popleft()
            identity = (owner, job)
            if identity not in seen:
                seen.add(identity)
                selected.append(identity)
                break
        if jobs:
            ring.append((owner, jobs))
    return selected, ring

projects = {
    "catalog": ["C1", "C1", "C2", "C3", "C4", "C5"],
    "hero": ["H1"],
    "social": ["S1", "S2"],
}
chosen, remainder = schedule(projects, 6)
assert [key for _, key in chosen] == ["C1", "H1", "S1", "C2", "S2", "C3"]
assert list(remainder[0][1]) == ["C4", "C5"]
print("poll", *(key for _, key in chosen))
print("carry", *remainder[0][1])
```

```text
poll C1 H1 S1 C2 S2 C3
carry C4 C5
```

The hero shot obtains the second slot. A duplicate entry for C1 consumes no second slot. Persist the ring’s next owner between batches so the same team cannot always go first.

The slot count is an application choice. Enforce next-eligible timestamps across batches, and scope the deduplication key to the owning account and credential version when task labels can collide. Reuse a status response only for authorized subscribers.
