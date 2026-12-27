# Thirty-six ad exports from eight products. Which edits actually need generation?

The example needs ten distinct shots for 36 exports. The creative choices that drive the count are the two additional demonstrations.

A team has eight products. Each gets three English hooks. Four products also get three Korean hooks, using the same footage. Two products need an additional physical demonstration clip. Build a work order that separates copy decisions from the footage a model has to make.

The planning assumption is one approved nine-second Muse 2 shot per product and one additional nine-second shot for each demonstration. A local editor combines the shots and overlays copy. The Deftrouter ad example shows how to test three opening lines against one background.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
work = []
for sku in range(1, 9):
    languages = ['en', 'ko'] if sku <= 4 else ['en']
    footage = [(sku, 'main')]
    if sku in (2, 6):
        footage.append((sku, 'demo'))
    for language in languages:
        for hook in 'ABC':
            work.append((sku, language, hook, tuple(footage)))

clips = {key for row in work for key in row[3]}
unit = 9 * D('0.016')
print('Exports', len(work), 'distinct shots', len(clips))
print('Estimated generation USD', unit * len(clips))
print('USD per export', unit * len(clips) / len(work))
assert len(work) == 36 and len(clips) == 10
```

```text
Exports 36 distinct shots 10
Estimated generation USD 1.440
USD per export 0.040
```

## What to send to production

Send the editor ten shot IDs and a 36-row export manifest. If the Korean variant changes the package artwork or shows different product handling, add that difference to the shot key. The footage can only be shared when the actual visuals and sound match.

The [browser editor](https://deftrouter.com/tools/product-photo-video-ad#reuse) works on one product at a time. This script models a production plan, with final assembly in editing software. It performs no batch rendering. Review fresh quotes for every unique shot. Localization, editing, rights and retakes remain separate expenses.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Opening layer comparison](https://deftrouter.com/tools/product-photo-video-ad#opening-test)
