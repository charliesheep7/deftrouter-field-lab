# Archive one Muse render and three exports without losing their lineage

An editor makes three clips from one rendered product shot. In the delivery folder, all three have the same product name and duration. Counting files as generations inflates the production report. Counting only generation IDs hides two deliverables.

The [Deftrouter opening comparison](https://deftrouter.com/tools/product-photo-video-ad#opening-test) demonstrates changing the text layer over shared footage. This offline manifest uses synthetic labels and filenames to preserve that distinction through a handoff.

```python
from collections import defaultdict

# Local delivery ID, render receipt, text revision, destination name.
rows = [
    ("ad-1", "source-1", "A", "deft-a.mp4"),
    ("ad-2", "source-1", "B", "deft-b.mp4"),
    ("ad-3", "source-1", "C", "deft-c.mp4"),
    ("ad-2", "source-1", "B", "deft-b.mp4"),
]

def catalog(entries):
    by_id, by_file = {}, {}
    sources = defaultdict(set)
    for item, receipt, revision, name in entries:
        record = (receipt, revision, name)
        if by_id.setdefault(item, record) != record:
            raise ValueError("delivery identity conflict")
        if by_file.setdefault(name.casefold(), item) != item:
            raise ValueError("destination collision")
        sources[receipt].add(item)
    return len(sources), len(by_id), sources

renders, exports, lineage = catalog(rows)
assert (renders, exports) == (1, 3)
assert lineage["source-1"] == {"ad-1", "ad-2", "ad-3"}
print("source receipts", renders, "distinct exports", exports)
try:
    catalog(rows + [("ad-4", "source-2", "D", "DEFT-A.mp4")])
except ValueError as error:
    print(error)
else:
    raise AssertionError("collision missed")
```

```text
source receipts 1 distinct exports 3
destination collision
```

The duplicate spreadsheet row has no effect. A distinct delivery trying to overwrite the same name triggers review, including on a case-insensitive filesystem.

Use durable local receipt references in a shared manifest and keep the full task mapping private. The source count measures distinct linked renders. Failed attempts, billed retakes and refunds require their own usage reconciliation.
