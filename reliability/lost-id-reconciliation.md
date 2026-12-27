# Three nearly identical tasks appeared after a lost response

Two editors render the same product with the same model and duration. A third job appears one second later. When one workstation loses its response, matching on model, price and time can attach the wrong customer’s output.

The [Deftrouter task log](https://deftrouter.com/usage-logs) is a place to investigate lost responses. This offline lab uses a synthetic export scoped to one team with simplified local columns. It ranks no candidate automatically. A separate local receipt is required to select one.

```python
rows = [
    ("A", "studio", "muse-video-2", 9, 101),
    ("B", "studio", "muse-video-2", 9, 102),
    ("C", "studio", "muse-video-2", 9, 103),
    ("D", "test", "muse-video-2", 9, 101),
]

def reconcile(rows, owner, model, seconds, window, recovered_id=None):
    lo, hi = window
    possible = {job for job, who, kind, length, at in rows
                if (who, kind, length) == (owner, model, seconds) and lo <= at <= hi}
    if recovered_id is not None and recovered_id in possible:
        return "confirm original receipt", recovered_id
    if not possible:
        return "expand the search", None
    return "manual investigation", len(possible)

def search(window, evidence=None):
    return reconcile(rows, "studio", "muse-video-2", 9, window, evidence)

assert search((100, 105))[1] == 3
assert search((101, 101))[0] == "manual investigation"
assert search((100, 105), "D")[0] == "manual investigation"
assert search((100, 105), "B")[1] == "B"
for result in (search((100, 105)), search((101, 101)), search((100, 105), "B")):
    print(*result)
```

```text
manual investigation 3
manual investigation 1
confirm original receipt B
```

Even the one-candidate window requires investigation. Clock skew, delayed logging and unrelated jobs can make a solitary match misleading. Time filters are useful for narrowing the search.

Keep tenant separation in the data source itself. Verify recovered IDs with the original key. If the outcome stays unclear, retain the request ID and timestamp for [support](https://deftrouter.com/help#contact) and leave paid resubmission disabled.
