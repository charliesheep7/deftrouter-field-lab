# Two short references can consume a second that your Wan calculator missed

Changing the second input from 1,500 to 1,501 milliseconds brings the combined billable length to 31 seconds. That exceeds the listed cap.

Suppose an editor reserves 27 seconds of output and attaches two clips measuring 1.5 seconds each. The public Wan 3.0 record caps combined time at 30 seconds. What changes if the edit system adds one millisecond to the second reference?

Round the sum of the measured input milliseconds up once, then add the requested output. Rounding every input separately overstates the first example. Dropping fractional seconds hides the failure in the second.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
rate = D('0.039')   # USD per billed second
ceiling = 30
def billed(inputs_ms, output):
    return output + (sum(inputs_ms) + 999) // 1000

for durations in ([1500, 1500], [1500, 1501]):
    seconds = billed(durations, 27)
    print(durations, seconds, 's', str(rate * seconds)+' USD' if seconds <= ceiling else 'over cap')
    print('Longest candidate output', ceiling - billed(durations, 0), 's')

assert billed([1500, 1500], 27) == 30
assert billed([1500, 1501], 27) == 31
assert 27 + sum((ms + 999)//1000 for ms in [1500, 1500]) == 31
```

```text
[1500, 1500] 30 s 1.170 USD
Longest candidate output 27 s
[1500, 1501] 31 s over cap
Longest candidate output 26 s
```

## The one-millisecond decision

Trim the input after measuring the file the service will actually receive, or reduce the output to 26 seconds. Store durations as integers in milliseconds until the explicit ceiling operation. The clip count, individual minima and total input cap also need checks.

This is a boundary test for the public combined-duration field and the 480p generation rate. A timecode display rounded to a tenth cannot establish actual eligibility. Verify the upload’s measured durations and get the exact quote.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#quote)
