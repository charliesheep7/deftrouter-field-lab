# When the lower Seedance unit rate produces the higher estimate

For eight seconds of 720p output, the calculated crossover is about 5.023 seconds of reference footage. A six-second input pushes the estimate above plain generation.

The 720p row for Seedance 2.0 lists a lower unit rate for video references. A dashboard that highlights the smaller number can steer the editor toward a more expensive request. The reference rate applies to combined input and output time.

Hold output at eight seconds. Find the reference length where the two estimates coincide, then test the whole seconds on either side. The comparison assumes one input video and allows the reference workflow to change the creative result.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
output = 8
plain = D('0.1134')
combined = D('0.06966')
baseline = plain * output
threshold = baseline / combined - output
print('Reference break-even', round(threshold, 3), 's')
print('Plain estimate', baseline, 'USD')
for duration in (4, 5, 6):
    estimate = combined * (duration + output)
    print(duration, 's input', estimate, 'USD', 'difference', estimate - baseline)
assert 5 < threshold < 6
assert 13 * combined < baseline < 14 * combined
```

```text
Reference break-even 5.023 s
Plain estimate 0.9072 USD
4 s input 0.83592 USD difference -0.07128
5 s input 0.90558 USD difference -0.00162
6 s input 0.97524 USD difference 0.06804
```

## Explain the crossover to an editor

At five seconds the arithmetic favors a reference. At six it favors the plain estimate. Give the producer both figures beside the actual clip length. Never drop the reference automatically to meet a budget. It may contain the only usable choreography.

This is a planning equation. It assumes exact whole-second lengths and the documented reference billing mode. Fractional duration, task type and rate changes call for a fresh quote. The exercise measures cost only.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#seedance-2.0/pricing)
