# What should a resolution picker show for a model with an empty list?

Keep the standard price visible and omit the resolution field for the two fixed-tier Kling examples.

Two video models in this Deftrouter snapshot have a price and an empty list of explicit resolutions. A careless dashboard could display a zero price or invent a 720p control. A safer design treats the pricing tier and the request field as separate pieces of information.

Test a named resolution against two standard-mode examples. Each row below contains the advertised resolutions and the generation rates per second in USD.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
rows = {'kling-2.6': ([], {'default': D('0.043')}),
 'kling-o1': ([], {'default': D('0.074')}),
 'muse-video-2': (['720p'], {'720p': D('0.016')})}

def choose(model, value=None):
    sizes, prices = rows[model]
    if not sizes and 'default' in prices and value is None:
        return {}, prices['default']
    if value in sizes and value in prices:
        return {'resolution': value}, prices[value]
    raise ValueError('No explicit price for this selection')

for model, selection in [('kling-2.6', None), ('kling-o1', None), ('muse-video-2', '720p')]:
    fields, rate = choose(model, selection)
    print(model, fields, 'USD/s', rate)
assert choose('kling-o1')[0] == {}
try:
    choose('kling-2.6', '720p')
except ValueError:
    print('Explicit 720p selection blocked')
else:
    raise AssertionError('A resolution was invented')
```

```text
kling-2.6 {} USD/s 0.043
kling-o1 {} USD/s 0.074
muse-video-2 {'resolution': '720p'} USD/s 0.016
Explicit 720p selection blocked
```

## A safe picker state

For the two Kling entries, label the tier “Standard” and omit the resolution field. For Muse, submit the selected resolution literally. The dictionaries printed here are fragments for the resolution control only. Read each model’s other options before sending a complete request.

A blank price needs its own unavailable state. A fixed price bucket does not reveal output pixel dimensions. Check the downloaded file when a placement has strict size rules. Recheck current options and quote your job before paying.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#kling-2.6)
