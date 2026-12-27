# How much of the download window did an outage consume?

The last successful status check showed a pending task at 09:02 UTC. After an outage, the next successful check reported completion at 09:47. Starting a fresh one-hour countdown at 09:47 could leave the editor too late.

[Deftrouter’s download guide](https://deftrouter.com/help#download) ties the one-hour window to completion. With only polling observations, bound the finish time. This offline example uses synthetic observations, assumes a consistent task timeline and uses integer minutes after 09:00 UTC.

```python
def window(last_pending, first_done, now, margin):
    if last_pending is None:
        return "unknown", None
    if not 0 <= last_pending <= first_done <= now or margin < 0:
        raise ValueError("invalid observation order")
    early = last_pending + 60
    late = first_done + 60
    safe = early - now - margin
    if now >= late:
        return "check saved history", 0
    if safe <= 0:
        return "attempt promptly, window uncertain", 0
    return "conservative minutes", safe

results = [window(2, 47, t, 3) for t in [47, 65, 108]]
assert results[0] == ("conservative minutes", 12)
assert results[1][0].endswith("uncertain")
assert results[2] == ("check saved history", 0)
assert window(None, 47, 47, 0)[0] == "unknown"
for minute, result in zip([47, 65, 108], results):
    print(minute, *result)
```

```text
47 conservative minutes 12
65 attempt promptly, window uncertain 0
108 check saved history 0
```

At 09:47, the conservative deadline is 10:02. Reserving three minutes leaves 12 minutes for transfer. At 10:05, only the optimistic estimate still fits. An unknown window also calls for immediate attention.

Use a trustworthy completion timestamp when available. If the normal window has closed, check whether History holds an unexpired saved copy. Always save a durable local copy promptly when permitted.
