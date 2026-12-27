# How much retake capacity buys a 90% planning target?

With the hypothetical 80% independent acceptance rate, a budget for 15 attempts covers the goal about 65% of the time. Eighteen attempts raise the modeled chance to about 95%.

A catalog team needs at least 12 usable six-second clips from a run of Magi 2 at 1080p. Finance budgets 15 attempts because 12 divided by 0.8 equals 15. An expected count still leaves substantial probability of coming up short.

Assume an illustrative 80% acceptance probability for each completed paid attempt. Compute the probability of reaching 12 approvals by summing the binomial tail. This is a planning model. No acceptance rate was measured for Magi 2.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from math import comb
from decimal import Decimal as D
goal, probability = 12, D('0.8')
clip = 6 * D('0.09')
def chance(attempts):
    return sum(comb(attempts, k) * probability**k * (1-probability)**(attempts-k)
               for k in range(goal, attempts+1))
n = next(attempts for attempts in range(goal, 101) if chance(attempts) >= D('0.9'))
for count in (15, n):
    print(count, 'attempts', round(100*chance(count), 2), '%', 'ceiling USD', count * clip)
assert chance(n-1) < D('0.9') <= chance(n)
assert chance(15) < D('0.9')
```

```text
15 attempts 64.82 % ceiling USD 8.10
18 attempts 94.87 % ceiling USD 9.72
```

## Budget for a probability, then review each take

Set aside the larger amount as a conditional retake reserve. Release it only for individually approved attempts. Stop once the editor has enough accepted clips. The printed ceiling assumes identical prices and that every planned attempt is paid.

Common failure causes such as a bad source still make repeated attempts dependent. If several labels fail in the same place, fix the source before spending the reserve. Replace the hypothetical acceptance rate with reviewed outcomes for comparable briefs and replace the price with a new quote.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#magi-2)
