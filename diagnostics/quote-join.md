# Why a seven-row video price widget misses ten models

The public rate map contains 17 video models and 46 prices. Seven sample totals illustrate a subset of that catalog.

Deftrouter’s public price response contains a short list of example videos and a larger tier map. Building a catalog from the examples alone drops valid public IDs. A buyer comparing model coverage would see an incomplete picture.

The extract lists every public video ID in the tier map and every example ID from the same response. For each full entry the tuple counts generation tiers and tiers with a separate reference rate. Count each rate once, even if it also appears in a model’s example.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
examples = ['seedance-1-0-pro-fast',
 'seedance-2.0-mini',
 'muse-video-2',
 'magi-2',
 'seedance-2.0',
 'seedance-2.0-fast',
 'seedance-2.5']
# public ID -> generation tiers, reference tiers
full = {'alibaba-happywan-prime': (2, 0),
 'google-gemini-omni-1.2-flash': (2, 0),
 'google-veo-3.1-lite': (2, 0),
 'happywan-video': (3, 0),
 'kling-2.6': (1, 0),
 'kling-4.5-preview': (2, 0),
 'kling-o1': (1, 0),
 'magi-2': (1, 0),
 'muse-video-2': (1, 0),
 'pixverse-7': (2, 0),
 'seedance-1-0-pro-fast': (1, 0),
 'seedance-2.0': (4, 4),
 'seedance-2.0-fast': (2, 2),
 'seedance-2.0-mini': (2, 2),
 'seedance-2.5': (4, 4),
 'wan-3.0': (2, 0),
 'wan-3.0-prime': (2, 0)}
assert len(set(examples)) == len(examples)
assert set(examples).issubset(full)
counts = [sum(column) for column in zip(*full.values())]
print('Example models', len(examples))
print('Tier map models', len(full))
print('Models missing from the widget', len(set(full)-set(examples)))
print('Generation and reference prices', counts)
assert counts == [34, 12]
```

```text
Example models 7
Tier map models 17
Models missing from the widget 10
Generation and reference prices [34, 12]
```

## Three views for three audiences

For a catalog, enumerate the `video_pricing` map and join supported fields from the capability record using public IDs. Use the `videos` array to illustrate sample durations. Display the date on stored examples. Check for missing prices and pauses when refreshing the list.

Public discovery describes a broader market than one customer’s permissions. Verify access through the authenticated model list when building a selector for a particular key, and request a fresh quote for its selected combination.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#first-request)
