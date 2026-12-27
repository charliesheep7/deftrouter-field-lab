# Will both reference frames still exist when the render starts?

A merchandiser approves a video several minutes after uploading the first frame. The second frame arrived later and has more time remaining. Treat the pair as a single dependency with a deadline set by the first reference to expire.

Deftrouter returns `expires_in` with uploads. The [reference guide](https://deftrouter.com/help#reuse) describes their limited lifetime. Use one clock throughout this offline simulation. Synthetic times measure seconds from session start.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Upload:
    role: str
    sent_at: int
    expires_in: int

    def deadline(self):
        return self.sent_at + self.expires_in

def plan(files, now, queue_seconds, margin):
    arrival = now + queue_seconds + margin
    return {f.role: f.deadline() - arrival for f in files}

frames = [Upload("first", 0, 600), Upload("last", 175, 600)]
slack = plan(frames, now=490, queue_seconds=90, margin=30)
assert slack == {"first": -10, "last": 165}
refresh = [name for name, seconds in slack.items() if seconds <= 0]
assert refresh == ["first"]
assert plan(frames, 500, 70, 30)["first"] == 0
for name, extra in slack.items():
    print(name, f"{extra:+d} s")
print("revisit", *refresh)
```

```text
first -10 s
last +165 s
revisit first
```

The editor has 110 seconds left on the first frame, but the local queue and safety allowance consume 120. Starting the clock at upload dispatch gives a conservative estimate. A zero margin also fails the check.

This is for a new, unsent job. If a reference changes, obtain a fresh quote for the revised body. After a possible submission, preserve the original body and investigate the existing job first.
