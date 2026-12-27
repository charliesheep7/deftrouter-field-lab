# Can a client switch Seedance variants and preserve the selected resolution?

Only 480p and 720p are shared by all four variants here. A 4K project needs a user decision before switching to Fast or Mini.

An editing app exposes four Seedance variants. A user begins with 4K on Seedance 2.5 and switches to Mini. A stale dropdown can submit the old tier, while a silent fallback can deliver a lower resolution than the agreed master.

Build a transition report from the published resolution sets and defaults. The display label “4K” and the machine key “4k” should resolve to the same advertised value. Preserve the model’s original key when constructing the request.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
# variant -> default, advertised resolution keys
records = {'seedance-2.0': ('480p', ['1080p', '480p', '4k', '720p']),
 'seedance-2.0-fast': ('480p', ['480p', '720p']),
 'seedance-2.0-mini': ('720p', ['480p', '720p']),
 'seedance-2.5': ('480p', ['1080p', '480p', '4k', '720p'])}
def transition(model, requested):
    default, tiers = records[model]
    keys = {tier.casefold(): tier for tier in tiers}
    assert len(keys) == len(tiers)
    assert default.casefold() in keys
    if requested.casefold() in keys:
        return 'keep', keys[requested.casefold()]
    return 'ask before changing', default
for name in records:
    print(name, *transition(name, '4K'))
shared = set.intersection(*(set(tiers) for default, tiers in records.values()))
print('Shared tiers', sorted(shared))
assert transition('seedance-2.0-mini','4K')[0].startswith('ask')
assert shared == {'480p','720p'}
```

```text
seedance-2.0 keep 4k
seedance-2.0-fast ask before changing 480p
seedance-2.0-mini ask before changing 720p
seedance-2.5 keep 4k
Shared tiers ['480p', '720p']
```

## A switch the user can audit

The printed default is a suggestion to review. Send no job until the user accepts any change. The shared tier set also gives the QA team a way to design a controlled cross-variant comparison. Use the same resolution and duration for every arm, even where defaults differ.

Only the resolution dimension is compared here. A valid switch can still change maximum duration, reference limits, extension support and cost. Fetch the latest capability record and show a new quote with the revised settings.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#seedance-2.5)
