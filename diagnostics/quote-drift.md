# Why a nine-second Muse 2 estimate moved by $0.009

The public example records USD 0.135. Multiplying its duration by the separately observed rate gives USD 0.144. Neither number verifies a settled charge.

A producer copies the cost of the ZEST demo into a proposal for 40 products. Both estimates come from December 27, 2026. The saved quote for that single clip and the public rate visible later that day still disagree.

Keep two separate records in the proposal. One documents what the demo was quoted. The other estimates the next batch from the per-second rate. The archived request specified 720p, 9:16 and audio enabled.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
seconds, products = 9, 40
archived = D('0.135')
rate = D('0.016')
projection = seconds * rate
delta = projection - archived
assert archived / seconds == D("0.015")
assert delta == D("0.009")
print("Archived estimate", archived, 'USD')
print("Rate × duration", projection, 'USD')
print("40-clip difference", delta * products, 'USD')
```

```text
Archived estimate 0.135 USD
Rate × duration 0.144 USD
40-clip difference 0.360 USD
```

## Separate the illustration from the next order

Attach the original quote to the exact creative it describes. Before promising a campaign price, submit the intended settings to the [quote endpoint](https://deftrouter.com/help#quote) and record the time, public model ID, dimensions, duration, reference mode and response together. Editing an opening over existing footage adds no generation.

The original quote explicitly says the final charge was unverified. The discrepancy measures the risk of copying a historical number. It cannot tell us what was settled or why the numbers changed.

**Sources** · [Archived ZEST quote](https://deftrouter.com/tools/product-photo-video-ad/sample-quote.json) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [ZEST workflow](https://deftrouter.com/tools/product-photo-video-ad#ad-cost)
