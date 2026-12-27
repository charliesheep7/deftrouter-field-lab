# A $0.009 gap between a Muse 2 quote and a nine-second rate estimate

The public example records USD 0.135. Multiplying its duration by the separately observed rate gives USD 0.144. Neither number verifies a settled charge.

A producer copies the cost of the ZEST demo into a proposal for 40 products. Both inputs are dated December 27, 2026. The published quote omits some request fields, so this comparison cannot establish a rate change or reproduce the complete request.

Keep two separate records in the proposal. One documents what the demo was quoted. The other estimates the next batch from the per-second rate. The archived request specified 720p, 9:16 and audio enabled.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
import json
import sys
from pathlib import Path

seconds, products = 9, 40
archived = D('0.135')
rate = D('0.016')
if len(sys.argv) == 4 and sys.argv[1] == '--compare':
    def load(filename):
        return json.loads(Path(filename).read_text(encoding='utf-8'), parse_float=D)
    example, catalog = map(load, sys.argv[2:])
    job, quote = example['request'], example['response']
    if (catalog['currency'] != 'USD' or catalog['video_unit'] != 'second'
            or job['model'] != quote['model'] or job['duration'] != quote['seconds']):
        raise ValueError('Check units, model ID and duration before comparing')
    seconds, archived = quote['seconds'], quote['usd']
    tier = catalog['video_pricing'][job['model']][job['resolution']]
    rate = tier['generation']

projection = seconds * rate
delta = projection - archived
assert projection - delta == archived
print("Archived estimate", archived, 'USD')
print("Rate × duration", projection, 'USD')
print("40-clip difference", delta * products, 'USD')
```

```text
Archived estimate 0.135 USD
Rate × duration 0.144 USD
40-clip difference 0.360 USD
```

## Refresh the comparison

Save the [ZEST sample](https://deftrouter.com/tools/product-photo-video-ad/sample-quote.json) and the [public price feed](https://api.deftrouter.com/v1/pricing) as `sample-quote.json` and `pricing.json`. Save the script as `delta.py` and run `python3 delta.py --compare sample-quote.json pricing.json`. A positive difference means the rate-based projection is higher. A missing tier stops the calculation. This comparison uses the sample’s single generation rate and does not estimate reference-video charges.

## Separate the illustration from the next order

Attach the original quote to the exact creative it describes. Before promising a campaign price, submit the intended settings to the [quote endpoint](https://deftrouter.com/help#quote) and record the time, public model ID, dimensions, duration, reference mode and response together. Editing an opening over existing footage adds no generation.

The original quote explicitly says the final charge was unverified. The discrepancy measures the risk of copying a historical number. It cannot tell us what was settled or why the numbers changed.

**Sources** · [Archived ZEST quote](https://deftrouter.com/tools/product-photo-video-ad/sample-quote.json) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [ZEST workflow](https://deftrouter.com/tools/product-photo-video-ad#ad-cost)
