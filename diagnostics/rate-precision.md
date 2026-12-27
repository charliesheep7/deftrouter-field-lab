# Can an example total recover the original video rate?

Five published sample amounts reproduce exactly. Two differ from rate times duration by less than one millionth of a dollar each.

A spreadsheet divides a sample price by its duration and uses the result for every new order. Test that shortcut against seven real example rows from Deftrouter’s pricing response. The variables are model, sample seconds, published rate for that resolution and displayed example total in USD.

Keep decimal strings intact when importing the feed. Decimal arithmetic separates display precision from the rounding errors in binary floating-point math.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
samples = [('seedance-1-0-pro-fast', 2, D('0.0126'), D('0.0252')),
 ('seedance-2.0-mini', 4, D('0.0567'), D('0.2268')),
 ('muse-video-2', 10, D('0.016'), D('0.16')),
 ('magi-2', 5, D('0.09'), D('0.45')),
 ('seedance-2.0', 4, D('0.052731'), D('0.210924')),
 ('seedance-2.0-fast', 4, D('0.0421848'), D('0.16874')),
 ('seedance-2.5', 4, D('0.0771001875'), D('0.3084'))]
differences = {}
for name, seconds, rate, shown in samples:
    residual = shown - rate * seconds
    if residual:
        differences[name] = residual
        print(name, 'difference per example', format(residual, 'f'))
assert set(differences) == {'seedance-2.0-fast', 'seedance-2.5'}
print('Exact products', len(samples) - len(differences), 'of', len(samples))
```

```text
seedance-2.0-fast difference per example 0.0000008
seedance-2.5 difference per example -0.0000007500
Exact products 5 of 7
```

## What to keep in the spreadsheet

Two rows have a small residual, with opposite signs. Preserve the published unit rate in the estimate table and store the example amount separately. Dividing a rounded example by its duration would bake the residual into every future estimate for that tier.

A residual alone does not establish an incorrect bill. These are published examples. A [fresh quote](https://deftrouter.com/help#quote) is the appropriate next check for a specific job. To repeat the audit, join each entry in the videos list to its `video_pricing` record by public ID and resolution.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing)
