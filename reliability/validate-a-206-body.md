# A 206 response can still corrupt the end of an MP4

A downloader requests bytes 6 onward. A stale intermediary supplies a valid-looking partial response beginning at byte 5. Blindly appending it duplicates a byte and shifts every remaining offset.

Deftrouter describes [matching a resumed response](https://deftrouter.com/help#download). This offline client expects one identity-encoded suffix extending to the end of a known file. Its synthetic endpoint supplies a strong ETag, an identifier for the exact bytes of a representation. The last two tests show how an absent header or a file replaced at the same URL can defeat a length-only check. The example does not assume a real Deftrouter response supplies an ETag.

```python
import re

def join_tail(prefix, expected_size, stored_tag, status, content_range, chunk, response_tag):
    if status != 206 or not isinstance(content_range, str):
        return None
    if not stored_tag or stored_tag.startswith("W/") or stored_tag != response_tag:
        return None
    match = re.fullmatch(r"bytes ([0-9]+)-([0-9]+)/([0-9]+)", content_range)
    if match is None:
        return None
    try:
        start, end, total = map(int, match.groups())
    except ValueError:
        return None
    if total != expected_size or start != len(prefix) or start > end:
        return None
    if end != total - 1 or len(chunk) != end - start + 1:
        return None
    return prefix + chunk

prefix = b"ABCDEF"
tag = '"cut-1"'
tests = [
    (206, "bytes 6-9/10", b"GHIJ", tag),
    (206, "bytes 5-9/10", b"FGHIJ", tag),
    (206, "bytes 6-9/10", b"GHI", tag),
    (206, "bytes 6-9/11", b"GHIJ", tag),
    (200, "", b"ABCDEFGHIJ", tag),
    (206, None, b"GHIJ", tag),
    (206, "bytes 6-9/10", b"1234", '"cut-2"'),
]
outcomes = [join_tail(prefix, 10, tag, *row) for row in tests]
assert outcomes == [b"ABCDEFGHIJ"] + [None] * 6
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
6 keep prefix intact
7 keep prefix intact
```

Case 5 returns a full response. Stage it separately and validate it before replacing the partial. Case 6 lacks the range metadata. In case 7, appending `1234` would give a ten-byte file that passes every offset and size check. Its new tag reveals that the suffix comes from a different cut.

For real videos, parse the ETag and check the content encoding before calling the helper. This conservative policy chooses a fresh download when a strong validator is unavailable. Count streamed bytes in a temporary file and validate before merging. A server offering a shorter valid segment would need a different planner.
