# Why did a short upload stall while a longer one finished?

A video upload takes four minutes. Another takes just over two. The second has a long stretch without any new bytes. A dashboard that records only total duration cannot explain the difference.

The [Deftrouter upload reference](https://deftrouter.com/help#formats) describes a two-minute idle timeout. Use synthetic write observations offline to build an early warning at 90 seconds. The warning threshold belongs to this client.

```python
def gaps(events, now):
    last_time = progress_time = 0
    previous = 0
    intervals = []
    for at, sent in events:
        if not last_time <= at <= now or sent < previous:
            raise ValueError("nonmonotonic observation")
        last_time = at
        if sent > previous:
            intervals.append((progress_time, at))
            progress_time = at
            previous = sent
    intervals.append((progress_time, now))
    return max(intervals, key=lambda pair: pair[1] - pair[0])

runs = {
    "steady": ([(45, 100), (90, 200), (145, 300), (195, 400), (240, 500)], 240),
    "stuck": ([(5, 100), (45, 100), (90, 100), (120, 100)], 131),
}
for label, (trace, elapsed) in runs.items():
    start, end = gaps(trace, elapsed)
    print(label, end - start, "seconds without progress", "warn" if end - start >= 90 else "OK")

assert gaps(*runs["steady"]) == (90, 145)
assert gaps(*runs["stuck"]) == (5, 131)
assert gaps([], 20) == (0, 20)
```

```text
steady 55 seconds without progress OK
stuck 126 seconds without progress warn
```

Repeated callbacks reporting the same counter do not reset the timer. The stalled run has 126 seconds of silence despite four progress reports.

A local socket write can reach a proxy buffer before it reaches the service. These observations locate a problem worth investigating. They cannot identify the hop that timed out. Keep upload recovery separate from any paid video request.
