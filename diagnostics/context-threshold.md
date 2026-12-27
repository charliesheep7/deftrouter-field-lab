# The cost of one extra input token at a long-context boundary

Moving from 272,000 to 272,001 input tokens adds about USD 1.99 to this specific uncached example because both token rates change.

Suppose two uncached GPT-6.3 Astra requests each produce 1,600 output tokens. One has exactly 272,000 input tokens. The other has one more. A marginal pricing calculator might put only that extra token into the upper band.

The public Deftrouter guide applies long-context rates to the entire request above the input threshold. The following calculation treats input and output as separately metered, then compares both sides of the boundary in USD. All token counts are hypothetical.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
threshold = 272000
normal = D('7.2'), D('36')
long = D('14.4'), D('54')
def estimate(inputs, outputs):
    incoming, outgoing = long if inputs > threshold else normal
    return (inputs*incoming + outputs*outgoing) / 1_000_000

before, after = [estimate(n, 1600) for n in (threshold, threshold + 1)]
print('At threshold', before, 'USD')
print('One token over', after, 'USD')
print('Step', after - before, 'USD')
assert estimate(threshold, 0) == threshold * normal[0] / 1_000_000
assert after - before > 1
```

```text
At threshold 2.016 USD
One token over 4.0032144 USD
Step 1.9872144 USD
```

## When a one-number forecast is fragile

Log an estimate range when client and service token counts might straddle the threshold. Preserve required context and let the requester decide whether to split the task, adjust the brief or fund the larger estimate. A high output count alone does not select this band in the example.

This assumes uncached input, a fixed output length and no additional usage categories. Check the active price feed and model availability. Reconcile actual token categories against the completed request before using the estimate for reporting.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#gpt-6.3-astra/pricing)
