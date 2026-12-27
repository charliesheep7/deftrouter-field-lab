# The archive saved a video but its acknowledgment was lost

A completed Deftrouter video has already been downloaded. The archive service stores it successfully, then the client times out while waiting for the acknowledgment. Replaying the upload into a new destination can leave two copies with different review links.

This offline model gives an application-owned destination an idempotent commit operation. The video bytes, delivery ID and failure are synthetic. The [Deftrouter content step](https://deftrouter.com/help#download) has already finished before this local protocol starts.

```python
from hashlib import sha256

class Archive:
    def __init__(self):
        self.index = {}

    def commit(self, delivery, data, lose_ack=False):
        signature = sha256(data).hexdigest()
        prior = self.index.setdefault(delivery, signature)
        if prior != signature:
            raise ValueError("different bytes under the same delivery ID")
        if lose_ack:
            raise TimeoutError("lost acknowledgment")
        return delivery

archive = Archive()
try:
    archive.commit("cut-1", b"first edit", lose_ack=True)
except TimeoutError:
    print("client outcome unknown")
assert archive.commit("cut-1", b"first edit") == "cut-1"
assert len(archive.index) == 1
print("archive entries", len(archive.index))
try:
    archive.commit("cut-1", b"revised edit")
except ValueError as error:
    print(error)
else:
    raise AssertionError("conflicting version accepted")
```

```text
client outcome unknown
archive entries 1
different bytes under the same delivery ID
```

The model stores only fingerprints so repeated delivery of the same payload is easy to observe. A revised edit needs its own versioned destination. A real archive must commit the actual object and a durable index with an atomic uniqueness check, then acknowledge success.

Only apply this retry to a destination that guarantees those semantics. It confers no permission to retry a generation. Those two operations have separate identifiers and costs.
