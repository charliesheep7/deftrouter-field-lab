# When do reused Seedream references cost more than the output?

With three references on every 1.5K output, the 120-image example allocates USD 2.70 to references and USD 2.28 to output images.

A merchandising team has one approved set of reference images and 120 color variants. Uploading the set once simplifies operations. Each use of a reference still contributes to the Seedream 5.5 image estimate.

Compute the first whole number of references whose combined cost exceeds the output charge for each tier. Then price a 1.5K batch with three references per output. The model-specific schedule below separates the price of one image from the price of one reference.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
base = {'1.5K': D('0.019'),
 '1K': D('0.019'),
 '2K': D('0.0425'),
 '4K': D('0.074')}
fee = D('0.0075')
for tier, output in sorted(base.items()):
    count = int(output // fee) + 1
    assert (count-1)*fee <= output < count*fee
    print(tier, 'first count above base', count)
items, refs = 120, 3
images = items * base['1.5K']
references = items * refs * fee
print('Outputs USD', images)
print('References USD', references)
print('Combined USD', images + references)
assert references > images
```

```text
1.5K first count above base 3
1K first count above base 3
2K first count above base 6
4K first count above base 10
Outputs USD 2.280
References USD 2.7000
Combined USD 4.9800
```

## What a procurement sheet should show

The 1.5K batch spends more on its three references per request than on the outputs themselves. Run an approved small comparison with and without a redundant angle. Check label accuracy and color consistency before removing a reference from the entire batch.

The threshold calculation answers a cost question only. It does not authorize any reference count beyond the model’s limits. Check the current reference fee, supported count and output rate before spending. Other image models can have different rules.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#seedream-5-5/pricing)
