# Convert Retry-After into one deadline for a video status read

An operations dashboard polls a queued task every ten seconds. A temporary response arrives with a longer wait. Some gateways express that wait as seconds, others as an HTTP date.

The [Deftrouter error guide](https://deftrouter.com/help#common-errors) calls for respecting `Retry-After` on temporary read errors. This offline function computes the next eligible time for the same GET. All response times are synthetic.

```python
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

def delay(value, now, baseline=10):
    if value is None:
        return baseline
    if not isinstance(value, str):
        return None
    token = value.strip()
    if token.isascii() and token.isdecimal():
        if len(token) > 9:
            return None
        return max(baseline, int(token))
    try:
        stamp = parsedate_to_datetime(token)
        if stamp.tzinfo is None:
            return None
        from math import ceil
        return max(baseline, ceil((stamp - now).total_seconds()))
    except (TypeError, ValueError, OverflowError):
        return None

now = datetime(2026, 1, 1, 12, 0, 0, 250000, tzinfo=timezone.utc)
headers = [None, "3", "37", "Thu, 01 Jan 2026 12:00:25 GMT", "later"]
waits = [delay(v, now) for v in headers]
assert waits == [10, 10, 37, 25, None]
assert delay("9" * 5000, now) is None
assert delay(37, now) is None
for header, seconds in zip(headers, waits):
    print(header, "→", "review" if seconds is None else f"{seconds}s")
```

```text
None → 10s
3 → 10s
37 → 37s
Thu, 01 Jan 2026 12:00:25 GMT → 25s
later → review
```

The absolute date is 24.75 seconds away. Rounding up avoids an early request. A shorter hint retains the normal polling cadence. The nine-digit guard is a local scheduling policy. Larger integer hints go to review before conversion, so an oversized value cannot crash this path or cause a retry at the baseline delay.

Convert the chosen delay to a monotonic timer after interpreting the date. A long wait may exceed the local worker’s lifetime, in which case save the deadline with the task for the next worker. Keep this helper off all generation paths.
