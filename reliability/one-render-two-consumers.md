# Two queue consumers picked up the same approved video

A redelivered message reaches two workers before either sees a task ID. A client-side “look up then submit” check leaves a race between the read and the write. Make the claim itself an atomic insert.

This offline race uses two independent SQLite connections and a synthetic approval ID. A winner may enter a dispatch workflow. Neither thread sends a request. [Deftrouter’s submission guide](https://deftrouter.com/help#create-video) explains the separate request identifier to retain at that boundary.

```python
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier

def claim(path, barrier):
    db = sqlite3.connect(path, timeout=10)
    try:
        barrier.wait(timeout=5)
        with db:
            cursor = db.execute(
                "INSERT INTO claims(approval) VALUES (?) ON CONFLICT(approval) DO NOTHING",
                ("approved-take-41",),
            )
            return cursor.rowcount
    finally:
        db.close()

with TemporaryDirectory() as folder:
    path = Path(folder) / "claims.db"
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE claims(approval TEXT PRIMARY KEY)")
    db.close()
    gate = Barrier(2)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(claim, path, gate) for _ in range(2)]
        results = sorted(f.result() for f in futures)
    assert results == [0, 1]
    assert claim(path, Barrier(1)) == 0
    print("dispatch slots", sum(results))
    print("redelivery blocked", True)
```

```text
dispatch slots 1
redelivery blocked True
```

Use a stable business approval ID that survives queue retries. A deliberate retake gets a new approval. A new delivery of an old message keeps its existing ID.

This is a single-database guarantee. Separate machines with independent local files will each see a winner. A worker crash after claiming requires reconciliation before the claim can be resolved.
