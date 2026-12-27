# Can a 12-panel strip fit into one Seedream canvas?

Twelve frames at 512 pixels square fit the two tested bounds. Seventeen frames in one row violate the aspect-ratio limit at every cell size.

A design studio wants a horizontal proof sheet, with one square frame per beat in a stop-motion brief. The Deftrouter Seedream 5.5 guide gives an exact-size area window from 921,600 to 8,294,400 pixels and an aspect-ratio limit of 16:1. Satisfying the area test alone can still produce a strip that is too wide.

Calculate a range of candidate square cell sizes. The exercise uses a studio preference for multiples of 32 pixels. This grid is a design constraint chosen for the example.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from math import isqrt
low, high = 921_600, 8_294_400
def options(frames):
    if not 1 <= frames <= 16:
        return []
    return [side for side in range(32, isqrt(high // frames) + 1, 32)
            if side * side * frames >= low]

for frames in (12, 16, 17):
    cells = options(frames)
    if not cells:
        print(frames, 'split the strip')
        continue
    side = cells[-1]
    print(frames, 'cells', cells[0], 'to', side, 'largest canvas', frames*side, 'x', side)
    assert low <= frames * side**2 <= high
assert 12 * 512**2 <= high and 512 in options(12)
assert not options(17)
```

```text
12 cells 288 to 800 largest canvas 9600 x 800
16 cells 256 to 704 largest canvas 11264 x 704
17 split the strip
```

## When to assemble locally

Twelve 512-pixel cells give a 6,144 × 512 canvas within these two geometric bounds. For 17 panels a second row can reduce the aspect ratio before you change the cell resolution. Send panel guides to the designer and confirm whether a single composition is genuinely useful.

A single image call does not guarantee independent, equally sized panels. For strict alignment generate or photograph each cell separately and assemble the proof locally. Check current size support and the exact price for your chosen tier before ordering. This test makes no request.

**Sources** · [Deftrouter guide](https://deftrouter.com/help#seedream-5-5) · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing)
