# Which line in a Muse 2 receipt lets me recover my video?

A laptop shuts down while a [Deftrouter Muse 2 kit](https://deftrouter.com/tools/product-photo-video-ad#recovery) is running. The operator finds a receipt. It may contain a local submission identifier, a video task ID, or a partial write. Only a complete task ID from a trusted receipt can identify the video to the status endpoint.

The offline classifier below mirrors this kit’s two-line layout. It deliberately has no generation path. The examples use synthetic identifiers and print decisions only.

```python
import re

def classify(receipt):
    lines = receipt.splitlines()
    if not lines or not re.fullmatch(r"Idempotency-Key [a-f0-9]{32}", lines[0]):
        return "inspect the original receipt"
    if len(lines) == 1:
        return "look up the missing task in Task Logs"
    if len(lines) != 2 or not re.fullmatch(r"task_[A-Za-z0-9]{32}", lines[1]):
        return "hold for manual reconciliation"
    return "resume by task ID"

first = "Idempotency-Key " + "a" * 32 + "\n"
task = "task_" + "X" * 32
cases = [first, first + task[:12], first + task, first + task + "\n" + task]
actions = [classify(case) for case in cases]
assert actions.count("resume by task ID") == 1
assert actions[2] == "resume by task ID"
assert classify(task) == "inspect the original receipt"
for name, action in zip(["no ID", "torn line", "complete", "extra ID"], actions):
    print(name, "→", action)
```

```text
no ID → look up the missing task in Task Logs
torn line → hold for manual reconciliation
complete → resume by task ID
extra ID → hold for manual reconciliation
```

For the complete case, run `python3 render.py --resume TASK_ID` in the unzipped kit, replacing the placeholder with the receipt’s second line. Use the original API key locally. If the line is missing, check [Task Logs](https://deftrouter.com/usage-logs) before making any spending decision.

The pattern is specific to this kit revision. It cannot prove ownership, completion or whether money changed hands. A malformed receipt can still represent accepted work.
