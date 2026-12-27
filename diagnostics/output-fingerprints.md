# Can you recover an image model ID from three price points?

GPT Image 2.5 and 2.6 share all three standard price points in this extract. Price alone leaves the identity ambiguous.

A team receives cost exports that preserve output tier and rate but omit the public model ID. An analyst suggests joining each row back to the model catalog using its three prices. Test whether that reconstruction has a unique answer.

Select every image model with an explicit 1K, 2K and 4K tier, allowing a standard-mode prefix. Compare only the three amounts in order. The projection drops mode names on purpose to reproduce the information that the hypothetical export retained.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
from collections import defaultdict
prices = {'gpt-image-2': (D('0.024'), D('0.039'), D('0.065')),
 'gpt-image-2.5': (D('0.012'), D('0.035'), D('0.049')),
 'gpt-image-2.6': (D('0.012'), D('0.035'), D('0.049')),
 'nano-banana-3': (D('0.015'), D('0.019'), D('0.026')),
 'seedream-5-5': (D('0.019'), D('0.0425'), D('0.074'))}
index = defaultdict(list)
for model, row in prices.items():
    index[row].append(model)
for amounts, names in index.items():
    if len(names) > 1:
        print('Shared USD schedule', ' / '.join(map(str, amounts)))
        print('Candidates', ', '.join(names))
assert prices['gpt-image-2.5'] == prices['gpt-image-2.6']
assert len(index) < len(prices)
```

```text
Shared USD schedule 0.012 / 0.035 / 0.049
Candidates gpt-image-2.5, gpt-image-2.6
```

## A repair strategy for ambiguous exports

At least two public IDs have identical standard rates across all three sizes. Preserve the public model ID, requested mode, size and rate timestamp with every line item. For existing rows, report the candidate set until a receipt or a job record resolves the identity.

The overlap says nothing about model quality or input compatibility. A later price change can also make a historical receipt appear to match a different model. Use a fresh price table for future estimates and the original record for historical attribution.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#gpt-image-2.6)
