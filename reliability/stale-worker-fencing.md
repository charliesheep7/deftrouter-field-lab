# Stop an old downloader from overwriting a newer worker’s result

An archive worker pauses during a network interruption. Its lease expires and a replacement takes over. The first worker later wakes up holding stale data. Both workers can successfully read the [same Deftrouter video content](https://deftrouter.com/help#download), but only one should publish the delivery pointer.

This synthetic offline SQLite lab assigns an increasing generation number to every lease. Workers first stage data under distinct names, then compete to set a single pointer. There are no file transfers or external calls.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE jobs (name TEXT PRIMARY KEY, epoch INTEGER, path TEXT)")
db.execute("INSERT INTO jobs VALUES ('hero', 0, NULL)")

def acquire():
    with db:
        cursor = db.execute(
            "UPDATE jobs SET epoch=epoch+1 WHERE name='hero' AND path IS NULL"
        )
        if cursor.rowcount != 1:
            return None
        return db.execute("SELECT epoch FROM jobs WHERE name='hero'").fetchone()[0]

def publish(epoch, path):
    with db:
        result = db.execute(
            "UPDATE jobs SET path=? WHERE name='hero' AND epoch=? AND path IS NULL",
            (path, epoch),
        )
        return result.rowcount == 1

old = acquire()
new = acquire()  # An external scheduler has declared the first lease expired.
outcomes = [publish(old, "take-1.mp4"), publish(new, "take-2.mp4")]
assert outcomes == [False, True]
assert acquire() is None
assert not publish(old, "take-1.mp4")
print("accepted", outcomes)
print("live pointer", db.execute("SELECT path FROM jobs").fetchone()[0])
db.close()
```

```text
accepted [False, True]
live pointer take-2.mp4
```

A newer claim invalidates the old worker even if the old worker reaches the commit step first. A finished job cannot be claimed again. Store every attempt at a separate immutable location so a rejected worker cannot overwrite the bytes behind the winning pointer.

This example isolates the final compare-and-set operation. A scheduler must still enforce lease expiry, validate staged files, authorize workers and clean up rejected attempts after a safe retention interval.
