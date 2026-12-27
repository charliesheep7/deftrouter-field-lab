# Prove that a retry path cannot start another generation

A customer support command is supposed to fetch an existing clip. Someone adds a convenience fallback that creates a new video after three timeouts. A normal happy-path test would never exercise it.

Give the recovery code a narrow transport interface and test its entire request trace. The [Deftrouter status route](https://deftrouter.com/help#poll) and [content route](https://deftrouter.com/help#download) are the only destinations in this offline exercise. A synthetic task label keeps the example inert.

```python
def transport(task, events):
    path = "/v1/videos/" + task
    allowed = {("GET", path), ("HEAD", path + "/content"),
               ("GET", path + "/content")}
    trace = []
    def send(method, url):
        if (method, url) not in allowed:
            raise ValueError("outside recovery scope")
        trace.append((method, url))
        return next(events)
    return send, trace

def step(read, task):
    path = "/v1/videos/" + task
    state = read("GET", path)
    if state == "completed":
        return read("GET", path + "/content")
    if state in {"queued", "in_progress", "temporary_read_error"}:
        return "schedule later"
    return "investigate"

states = iter(["temporary_read_error"] * 3 + ["completed", "file"])
read, trace = transport("demo", states)
results = [step(read, "demo") for _ in range(4)]
assert results == ["schedule later"] * 3 + ["file"]
assert len(trace) == 5
for request in [("POST", "/v1/videos"), ("GET", "/v1/videos/other")]:
    try:
        read(*request)
    except ValueError:
        continue
    raise AssertionError("unexpected transport access")
print(len(trace), "authorized reads")
print("final result", results[-1])
```

```text
5 authorized reads
final result file
```

Each step represents a separate scheduled invocation. A production scheduler must apply the polling interval and any longer server-directed wait. The fake responses model decisions, and the final string stands in for MP4 bytes.

The transport only protects calls routed through it. Remove the full generation client from the recovery process and test that a changed task label also fails before any network access.
