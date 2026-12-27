# Which Seedance reference boards need a recut before a 2.5 trial?

A 1.2-second insert fits the tested 2.0 aggregate window alongside 2.8 seconds of footage, but fails the 2.5 per-clip minimum.

A team migrates saved reference boards from Seedance 2.0 to 2.5. The newer row advertises more clips and more total time. A board of quick inserts can still fail a minimum on individual clips.

Check the old aggregate window and the new per-clip floor separately. The first array is a cut with a short insert. The second is a longer board with four shots. The third is a control. Each synthetic duration is in milliseconds.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
# maximum clips, aggregate minimum, aggregate maximum, per-clip minimum if shown
rules = {'seedance-2.0': (3, 1801, 15199, None), 'seedance-2.5': (10, 2000, 30000, 2000)}
def screen(cuts, rule):
    count, low, high, clip = rule
    if len(cuts) > count:
        return 'clip count'
    if not low <= sum(cuts) <= high:
        return 'total duration'
    if clip is not None and min(cuts) < clip:
        return 'short insert'
    return 'passes listed checks'

boards = [[1200, 2800], [4000, 4000, 4000, 4000], [2000, 2500]]
for board in boards:
    print(board, [screen(board, rule) for rule in rules.values()])
assert screen(boards[0], rules['seedance-2.5']) == 'short insert'
assert screen(boards[1], rules['seedance-2.0']) == 'clip count'
```

```text
[1200, 2800] ['passes listed checks', 'short insert']
[4000, 4000, 4000, 4000] ['clip count', 'passes listed checks']
[2000, 2500] ['passes listed checks', 'passes listed checks']
```

## A recut queue for migration day

Send the first board to the editor with the offending timecode. Extend the insert with intentional handles if the art direction permits. Board two illustrates why a migration can also rescue a previously overlong composition.

An absent per-clip floor in this projection means that the test makes no decision on that dimension. Passing the screen gives a candidate for a real quote. Recheck the current fields, reference types, ownership and upload requirements before proceeding.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#seedance-2.5)
