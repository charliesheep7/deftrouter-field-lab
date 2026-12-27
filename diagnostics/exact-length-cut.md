# Can three fixed-duration clips fill a 23-second slot exactly?

Five, eight and ten seconds meet the target with two cuts. At the snapshot rates, the three clips total an estimated USD 0.997 before editing.

An editor has a 23-second sponsor slot and two approved source models. The first offers 5 or 10 seconds. The second offers exactly 8. A validator that checks only minimum and maximum would admit unsupported lengths such as 7 seconds.

Use a small search to minimize cuts, then cost. This planning exercise permits mixing source models and assumes hard cuts without transitions. The Veo figure uses 720p and the Kling figure uses its default tier.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from itertools import combinations_with_replacement
from decimal import Decimal as D
options = {'google-veo-3.1-lite': ([8], D('0.044')),
 'kling-2.6': ([5, 10], D('0.043'))}
shots = [(model, sec, sec * rate)
         for model, (lengths, rate) in options.items() for sec in lengths]
candidates = []
for count in range(1, 5):
    for plan in combinations_with_replacement(shots, count):
        if sum(sec for sec_model, sec, usd in plan) == 23:
            candidates.append((count, sum(row[2] for row in plan), plan))
count, price, selected = min(candidates)
assert count == 3 and sorted(row[1] for row in selected) == [5, 8, 10]
for model, sec, amount in selected:
    print(model, sec, 's', amount, 'USD')
print('Estimated total', price, 'USD')
```

```text
google-veo-3.1-lite 8 s 0.352 USD
kling-2.6 5 s 0.215 USD
kling-2.6 10 s 0.430 USD
Estimated total 0.997 USD
```

## Turn the result into an edit list

Five seconds can introduce the problem, ten can demonstrate a solution and eight can hold the offer. Reorder the cuts after reviewing continuity. A dissolve that overlaps two clips would shorten the assembled timeline, so reserve extra handles or use a hard cut.

The search matches time only. Check dimensions, audio and whether your account can use both models. Request individual quotes for the three jobs. If mixing models breaks your style guide, retain the original single-model constraint and plan a trim.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#quote)
