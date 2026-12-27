# A missing 4 MP fast price can silently break an image configurator

At 4 MP, the snapshot lists a Quality price and leaves Fast unpriced. Choosing Fast at the next larger listed size would actually raise the estimate.

A designer selects “fast” and 4 MP in separate menus. Both labels exist in the Deftrouter FLUX 3.1 price feed. Their combination was absent in the snapshot. Computing a Cartesian product of the controls would present a choice for which the client cannot display a supported price.

Split each published key into a mode and an integer megapixel label. Sorting the integer avoids placing 12 MP before 2 MP. Return only priced paths and ask the designer to review a different mode or size.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
prices = {'fast-12mp': D('0.099'),
 'fast-16mp': D('0.125'),
 'fast-1mp': D('0.017'),
 'fast-2mp': D('0.027'),
 'fast-8mp': D('0.075'),
 'quality-12mp': D('0.225'),
 'quality-16mp': D('0.299'),
 'quality-1mp': D('0.034'),
 'quality-2mp': D('0.047'),
 'quality-4mp': D('0.067'),
 'quality-8mp': D('0.145')}
matrix = {}
for token, amount in prices.items():
    mode, level = token.rsplit('-', 1)
    matrix.setdefault(mode, {})[int(level.removesuffix('mp'))] = amount

for mode in sorted(matrix):
    print(mode, sorted(matrix[mode]))
missing = set(matrix['quality']) - set(matrix['fast'])
assert missing == {4}
for mode, level in [('fast', 4), ('quality', 4), ('fast', 8)]:
    price = matrix[mode].get(level)
    print(mode, level, 'MP', 'unpriced' if price is None else str(price)+' USD')
```

```text
fast [1, 2, 8, 12, 16]
quality [1, 2, 4, 8, 12, 16]
fast 4 MP unpriced
quality 4 MP 0.067 USD
fast 8 MP 0.075 USD
```

## Keep the choice with the designer

When 4 MP is mandatory, quote the listed quality path. If the client wants the fast mode, ask whether a different size is acceptable. Automatically changing either control can change both the creative and the budget.

The missing entry is a dated observation. It does not establish a permanent model limitation. Refresh the public table, check the current model options and check key access before placing an order.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#flux-3.1)
