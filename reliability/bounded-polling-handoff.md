# How to leave a serverless worker before its timeout

A hosted function has 28 seconds to run. It needs four seconds to persist a handoff, and the status request has a five-second upper budget. A ten-second sleep after every read could strand the worker mid-request.

Use the [Deftrouter polling states](https://deftrouter.com/help#poll) to decide when to exit. This offline simulation uses synthetic responses and advances a virtual clock. Its handoff retains the existing task and the next eligible read time.

```python
def run(task, responses, lifetime, reserve=4, read_cap=5):
    now = due = reads = 0
    observations = iter(responses)
    while due + read_cap + reserve <= lifetime:
        now = due
        elapsed, state = next(observations)
        assert 0 <= elapsed <= read_cap
        now += elapsed
        reads += 1
        if state in {"completed", "failed"}:
            return state, task, reads, None
        if state not in {"queued", "in_progress"}:
            return "review", task, reads, None
        due = now + 10
    return "handoff", task, reads, due

trace = [(3, "queued"), (4, "in_progress"), (2, "completed")]
small = run("clip-K", trace, 28)
large = run("clip-K", trace, 45)
assert small == ("handoff", "clip-K", 2, 27)
assert large == ("completed", "clip-K", 3, None)
assert run("clip-K", [], 8)[2] == 0
print("28-second worker", *small)
print("45-second worker", *large)
```

```text
28-second worker handoff clip-K 2 27
45-second worker completed clip-K 3 None
```

At second 17, the next read is due at 27. Starting it could consume up to second 32 and leave no persistence time. The shorter worker hands the job off immediately. A local time budget expiring says nothing about the generation’s final state.

For a real worker, use a monotonic clock within the invocation. Store a UTC timestamp or a delayed queue message at handoff because elapsed seconds from one process have no meaning inside another.
