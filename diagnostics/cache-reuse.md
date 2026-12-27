# How many successful prefix reads repay a cache write?

One successful read offsets a normal write in this example. The one-hour write needs two successful reads.

A long policy prefix appears in several short reviews. The team wants to know how often it must actually hit the cache to justify a write. Model the prefix in isolation using GPT-6.3 Astra’s public ordinary-band rates. Each copy contains 40,000 tokens.

Assume the first prefix is billed at one listed write rate. Each successful reuse is billed at the read rate instead of the ordinary input rate. Hold the other input and all output constant. This compares billing categories and makes no assumption that the client can force a write or select a lifetime.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
normal, read = D('7.2'), D('0.36')
writes = {'cache_write': D('9'), 'cache_write_1h': D('18')}
million_tokens = D('0.04')

for category, write in writes.items():
    hits = 0
    while write + hits * read >= (hits + 1) * normal:
        hits += 1
    saving = ((hits + 1)*normal - write - hits*read) * million_tokens
    assert saving > 0
    assert write + (hits-1)*read >= hits*normal
    print(category, 'reads to save', hits, 'first saving USD', saving.normalize())
```

```text
cache_write reads to save 1 first saving USD 0.2016
cache_write_1h reads to save 2 first saving USD 0.1152
```

## A measurement plan for a prefix-heavy service

Count successful reads from actual usage records. Five repeated calls with unique prefixes may yield zero reads. A rewrite after expiry changes the calculation by introducing another write. Break the run into intervals that contain one observed write each.

These figures exclude long-context pricing and any extra uncached content. Before making a commitment, verify today’s input, read and write rates and confirm the accounting categories available on the route.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#gpt-6.3-astra/pricing)
