# What if the server answers a range request with the whole file?

A phone loses its connection midway through a download. The next response is HTTP 200 with a complete representation. Truncating the old partial immediately would destroy its useful prefix if the new connection also breaks.

The [Deftrouter MP4 guide](https://deftrouter.com/help#download) treats 200 as a full file. This offline exercise models replacement of a dedicated, task-owned partial using a temporary sibling. It uses synthetic bytes and writes only inside a temporary folder.

```python
from pathlib import Path
from tempfile import TemporaryDirectory, NamedTemporaryFile
import os

def replace_partial(partial, chunks, expected):
    with NamedTemporaryFile(dir=partial.parent, delete=False) as temp:
        candidate = Path(temp.name)
        try:
            for block in chunks:
                temp.write(block)
            if temp.tell() != expected or expected <= 0:
                raise EOFError("incomplete replacement")
            temp.flush()
            os.fsync(temp.fileno())
        except BaseException:
            temp.close()
            candidate.unlink(missing_ok=True)
            raise
    try:
        os.replace(candidate, partial)
    finally:
        candidate.unlink(missing_ok=True)

with TemporaryDirectory() as folder:
    partial = Path(folder) / "demo.part"
    partial.write_bytes(b"ABC")
    try:
        replace_partial(partial, [b"AB", b"CD"], 6)
    except EOFError:
        print("interrupted", partial.read_text())
    assert partial.read_bytes() == b"ABC"
    replace_partial(partial, [b"AB", b"CDEF"], 6)
    assert partial.read_bytes() == b"ABCDEF"
    assert list(Path(folder).iterdir()) == [partial]
    print("complete", partial.read_text())
```

```text
interrupted ABC
complete ABCDEF
```

Keeping the temporary file on the same filesystem lets the rename replace the path atomically under normal local filesystem semantics. A single writer owns this partial. Do not apply replacement to an existing customer delivery.

Validate the HTTP status, media type and task identity before calling this helper. For crash durability requirements, account for directory synchronization and filesystem behavior as well.
