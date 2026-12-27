# What should survive a crash between sending a render and saving its ID?

The dangerous window in an asynchronous video client starts after the first paid request may have left the machine. A restart needs evidence even when there is no task ID yet. This model commits a local intent before crossing that boundary and records the remote ID in a separate transaction.

[Deftrouter’s video submission instructions](https://deftrouter.com/help#create-video) distinguish the request’s idempotency key from the returned video ID. Here `ticket` stands in for the first value in a synthetic offline example. A temporary SQLite database simulates restarts without making network calls.

```python
import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path

def checkpoint(path, statement, args=()):
    db = sqlite3.connect(path)
    try:
        with db:
            db.execute(statement, args)
    finally:
        db.close()

def on_restart(path):
    db = sqlite3.connect(path)
    try:
        row = db.execute("SELECT task FROM intents WHERE ticket=?", ("toy-7",)).fetchone()
    finally:
        db.close()
    if row is None:
        return "no local evidence"
    return "check Task Logs" if row[0] is None else "resume status reads"

with TemporaryDirectory() as folder:
    path = Path(folder) / "journal.db"
    checkpoint(path, "CREATE TABLE intents(ticket TEXT PRIMARY KEY, task TEXT)")
    states = [on_restart(path)]
    checkpoint(path, "INSERT INTO intents VALUES (?, NULL)", ("toy-7",))
    states.append(on_restart(path))
    # The simulated server reply arrives after the local intent is durable.
    checkpoint(path, "UPDATE intents SET task=? WHERE ticket=?", ("clip-9", "toy-7"))
    states.append(on_restart(path))

assert states == ["no local evidence", "check Task Logs", "resume status reads"]
print(" → ".join(states))
```

```text
no local evidence → check Task Logs → resume status reads
```

Try stopping after the insert. Both a crash immediately before sending and a lost response after acceptance leave the same local record. That ambiguity is why restart logic must consult task history.

A real journal belongs on durable, access-controlled storage. Keep the exact submitted bytes and an immutable reference to the original credential in protected storage. Never place a raw API key in a support attachment.
