# Which shots deserve the limited 720p upgrade budget?

Upgrade the gesture and packshot. Across all 16 mixes that combination earns the most priority points and leaves 2.7 cents in the example budget.

A producer has $1.40 for four HappyWan shots. Every shot is required. The 480p draft rate covers the full set, but upgrading all four to 720p exceeds the allowance. Which mix preserves the shots the producer values most?

The producer assigns priority points to each shot. The weights express editorial preference. Test all sixteen possible choices. Prefer higher total priority, then lower estimated cost for ties. The example assumes text-only generation with no video references.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from itertools import product
from decimal import Decimal as D
low, high = D('0.047'), D('0.095')
shots = [('title', 3, 3), ('texture', 6, 7), ('gesture', 4, 4), ('pack', 6, 8)]
budget = D('1.40')
choices = []
for flags in product((0, 1), repeat=len(shots)):
    cost = sum(s[1]*(high if f else low) for s,f in zip(shots,flags))
    if cost <= budget:
        names = [s[0] for s,f in zip(shots,flags) if f]
        points = sum(s[2]*f for s,f in zip(shots,flags))
        choices.append((points, -cost, names))
score, negative, upgrades = max(choices)
print('Upgrade', upgrades)
print('Points', score, 'estimated USD', -negative)
print('Unspent USD', budget + negative)
assert upgrades == ['gesture', 'pack']
assert sum(s[1] * high for s in shots) > budget
```

```text
Upgrade ['gesture', 'pack']
Points 12 estimated USD 1.373
Unspent USD 0.027
```

## A practical review constraint

Assign the result to a shot list, then inspect the transition between resolutions before booking the whole run. If one visible product must stay consistent across two cuts, add a constraint that links their choices and rerun the enumeration.

This solves a tiny allocation problem, with one render per shot and no retakes. It cannot predict perceived detail. Replace each modeled cost with an exact quote for the corresponding shot and tier before approving any generation.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#happywan-video)
