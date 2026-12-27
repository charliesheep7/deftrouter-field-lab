# Detect a truncated video before sending it to an editor

A client saved a file ending in `.mp4`. The content type looks right, but the connection may have ended inside the media payload. A cheap structural check can catch some broken transfers before an editor opens them.

[Deftrouter delivers completed clips as MP4](https://deftrouter.com/help#download). This offline exercise reads synthetic top-level box headers, including extended sizes. The payloads below are deliberately too small to contain playable media.

```python
from struct import pack, unpack_from

def scan(data):
    pos = 0
    kinds = []
    while pos < len(data):
        remaining = len(data) - pos
        if remaining < 8:
            raise ValueError("partial header")
        size, kind = unpack_from(">I4s", data, pos)
        header = 8
        if size == 1:
            if remaining < 16:
                raise ValueError("partial extended header")
            size = unpack_from(">Q", data, pos + 8)[0]
            header = 16
        elif size == 0:
            size = remaining
        if size < header or size > remaining:
            raise ValueError("box exceeds boundary")
        kinds.append(kind.decode("ascii"))
        pos += size
    return kinds

sample = pack(">I4s", 12, b"ftyp") + b"demo"
sample += pack(">I4sQ", 1, b"mdat", 20) + b"data"
assert scan(sample) == ["ftyp", "mdat"]
assert scan(pack(">I4s", 0, b"free")) == ["free"]
print("boxes", *scan(sample))
for damaged in [sample[:-1], sample[:15], sample[:21]]:
    try:
        scan(damaged)
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("truncation missed")
```

```text
boxes ftyp mdat
box exceeds boundary
partial header
partial extended header
```

All three damaged fixtures keep the original file extension and first bytes. The scanner distinguishes a truncated payload from two kinds of incomplete headers.

Passing this test says only that the scanned box boundaries fit. A missing complete box, a zero-size final box, corrupt codecs or invalid timestamps can still escape it. Run a real media decoder before delivery and retain the task ID for another authorized download if needed.
