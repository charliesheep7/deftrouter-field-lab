# Which models survive a 32-second single-take brief at 1080p?

Three models satisfy the final length and 1080p filters. Only HappyWan Video also lists 720p for the review pass.

The talent needs one continuous walk through a showroom. A stitched sequence is a different deliverable. First filter Deftrouter’s public capability list for a long enough take and a named resolution. The extract includes every row in the snapshot whose maximum reaches 30 seconds. Each row stores minimum, maximum and advertised tiers.

The second pass tests a client request to deliver a 720p draft from the same model. Explicit generation tiers matter when the brief forbids local resizing.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
rows = {'alibaba-happywan-prime': (2, 45, ['1080p', '480p']),
 'happywan-video': (2, 45, ['1080p', '480p', '720p']),
 'kling-4.5-preview': (3, 45, ['1080p', '480p']),
 'magi-2': (4, 30, ['1080p']),
 'muse-video-2': (4, 30, ['720p']),
 'pixverse-7': (3, 60, ['480p', '720p']),
 'seedance-2.5': (4, 30, ['1080p', '480p', '4k', '720p']),
 'wan-3.0': (2, 30, ['1080p', '480p']),
 'wan-3.0-prime': (2, 30, ['1080p', '480p'])}
def shortlist(length, tiers):
    return sorted(model for model, (low, high, supported) in rows.items()
                  if low <= length <= high and tiers.issubset(supported))

final = shortlist(32, {'1080p'})
both = shortlist(32, {'720p', '1080p'})
print('1080p candidates', ', '.join(final))
print('Both tiers', ', '.join(both))
assert len(final) == 3 and both == ['happywan-video']
assert not shortlist(46, {'1080p'})
```

```text
1080p candidates alibaba-happywan-prime, happywan-video, kling-4.5-preview
Both tiers happywan-video
```

## The hidden cost of a review format

The draft requirement narrows the shortlist from three names to one. Ask whether the editor can downscale a single master. If that is acceptable, restore all three candidates and compare the cost of a master with the cost of a draft plus a separate master. Two generations may differ even with an identical brief.

These checks use advertised bounds. They do not verify key access, accepted reference combinations, output quality or the ability to maintain a continuous shot. Re-read the current model record and quote a valid payload before committing.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#quote)
