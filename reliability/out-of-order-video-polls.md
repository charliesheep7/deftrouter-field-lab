# Keep a late poll from reopening a completed video

A browser tab and a worker read the same task. One response spends several seconds in a queue. The completed result arrives first, then an earlier in-progress update lands. A last-write-wins dashboard can hide the download button.

Deftrouter’s [video polling guide](https://deftrouter.com/help#poll) defines the states used below. The reducer treats conflicting terminal reports as an incident requiring a fresh check. The offline trace is synthetic and deliberately includes that fault.

```python
active = {"queued": 0, "in_progress": 1}
terminal = {"completed", "failed"}

def absorb(current, incoming):
    if incoming not in terminal and incoming not in active:
        return current, "inspect unfamiliar state"
    if current in terminal:
        if incoming in terminal and incoming != current:
            return current, "conflict"
        return current, "already settled"
    if current in active and incoming in active and active[incoming] < active[current]:
        return current, "ignore regression"
    return incoming, "accept"

trace = ["queued", "in_progress", "queued", "completed", "in_progress", "failed"]
state = None
review = False
for item in trace:
    state, decision = absorb(state, item)
    review |= decision in {"conflict", "inspect unfamiliar state"}
    print(item, "→", state, "/", decision)

assert state == "completed" and review
assert absorb("failed", "queued") == ("failed", "already settled")
assert absorb(None, "paused") == (None, "inspect unfamiliar state")
```

```text
queued → queued / accept
in_progress → in_progress / accept
queued → in_progress / ignore regression
completed → completed / accept
in_progress → completed / already settled
failed → completed / conflict
```

Use a separate reducer for each task ID. Persist the review flag across restarts and block automated downstream delivery when it is set. The saved state records the last accepted observation, even if a new report makes it uncertain.

Treat the progression rule as a local display policy. A new authoritative status read or a support investigation must resolve an actual conflict. A poll’s arrival order cannot do that.
