# A 206 response can still corrupt the end of an MP4

A downloader requests bytes 6 onward. A stale intermediary supplies a valid-looking partial response beginning at byte 5. Blindly appending it duplicates a byte and shifts every remaining offset.

Deftrouter describes [matching a resumed response](https://deftrouter.com/help#download). This strict offline version expects one identity-encoded suffix extending to the end of a known file. The tiny payload is synthetic text so each byte position is visible.

```python
import re

def join_tail(prefix, expected_size, status, content_range, chunk):
    match = re.fullmatch(r"bytes ([0-9]+)-([0-9]+)/([0-9]+)", content_range)
    if status != 206 or match is None:
        return None
    start, end, total = map(int, match.groups())
    if total != expected_size or start != len(prefix) or start > end:
        return None
    if end != total - 1 or len(chunk) != end - start + 1:
        return None
    return prefix + chunk

prefix = b"ABCDEF"
tests = [
    (206, "bytes 6-9/10", b"GHIJ"),
    (206, "bytes 5-9/10", b"FGHIJ"),
    (206, "bytes 6-9/10", b"GHI"),
    (206, "bytes 6-9/11", b"GHIJ"),
    (200, "", b"ABCDEFGHIJ"),
]
outcomes = [join_tail(prefix, 10, *row) for row in tests]
assert outcomes == [b"ABCDEFGHIJ", None, None, None, None]
assert prefix == b"ABCDEF"
for i, result in enumerate(outcomes, 1):
    print(i, "append validated" if result else "keep prefix intact")
```

```text
1 append validated
2 keep prefix intact
3 keep prefix intact
4 keep prefix intact
5 keep prefix intact
```

The final case is a full response. Stage it separately and validate it before replacing the partial. A server that sends a shorter valid segment also fails this deliberately strict single-suffix policy.

For real videos, count streamed bytes in a temporary file and verify representation consistency before merging. A correct length alone cannot prove that two fragments came from the same asset.
