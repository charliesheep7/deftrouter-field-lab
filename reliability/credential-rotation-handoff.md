# Keep old video jobs reachable during a planned key rotation

A scheduled worker picks up a completed clip after a normal credential rotation. Its default key has changed. Which credential should the worker use to retrieve the video?

Deftrouter’s [download instructions](https://deftrouter.com/help#download) require the original key. This offline planner stores only synthetic credential-version labels. It identifies old jobs that still need access before a planned retirement. It cannot read, issue or revoke a credential.

```python
jobs = [
    ("spring", "v1", "queued", False),
    ("launch", "v1", "completed", False),
    ("detail", "v1", "completed", True),
    ("summer", "v2", "in_progress", False),
]

def work(rows, available):
    for label, version, status, saved in rows:
        if status == "completed" and saved:
            continue
        if version not in available:
            action = "escalate access"
        elif status == "completed":
            action = "download"
        elif status in {"queued", "in_progress"}:
            action = "poll"
        else:
            action = "inspect outcome"
        yield label, version, action

before = list(work(jobs, {"v1", "v2"}))
after = list(work(jobs, {"v2"}))
assert [row[0] for row in before if row[1] == "v1"] == ["spring", "launch"]
assert sum(a == "escalate access" for _, _, a in after) == 2
assert all(v == "v1" for _, v, a in after if a.startswith("escalate"))
for row in before:
    print(*row)
print("blocked if v1 unavailable", sum(a == "escalate access" for _, _, a in after))
```

```text
spring v1 poll
launch v1 download
summer v2 poll
blocked if v1 unavailable 2
```

One completed job still needs its file. Another has a verified archive copy and can leave this queue. Before routine retirement, check pending work, undelivered results and any separate support obligations.

For a suspected compromise, follow incident response procedures immediately. A delivery deadline is never a reason to keep a compromised credential active. Route blocked jobs to an authorized operator.
