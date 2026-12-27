# A partial MP4 survived a reboot. Which bytes should the client request?

A staging folder contains the first 512 KiB of a video. Before sending a Range header, establish that the partial belongs to this exact task and the content endpoint supports byte ranges.

[Deftrouter’s recovery instructions](https://deftrouter.com/help#download) begin with HEAD on the same content URL. This offline planner uses synthetic response headers. It deliberately prefers a fresh download when the remote size is unknown.

```python
def next_read(stored_job, job, stored_size, heads):
    if stored_job != job or stored_size < 0:
        return "isolate partial"
    headers = {k.lower(): v.strip() for k, v in heads.items()}
    value = headers.get("content-length", "")
    if not value.isascii() or not value.isdecimal() or int(value) <= 0:
        return "fresh GET"
    length = int(value)
    if stored_size > length:
        return "isolate partial"
    if stored_size == length:
        return "verify existing file"
    units = {x.strip().lower() for x in headers.get("accept-ranges", "").split(",")}
    if stored_size and "bytes" in units:
        return f"Range: bytes={stored_size}-"
    return "fresh GET"

head = {"Accept-Ranges": "bytes", "Content-Length": "1048576"}
plans = [next_read("A", "A", size, head) for size in [0, 524288, 1048576, 1048577]]
assert plans[1] == "Range: bytes=524288-"
assert next_read("B", "A", 2, head) == "isolate partial"
assert next_read("A", "A", 2, {"Content-Length": "8"}) == "fresh GET"
print(*plans, sep="\n")
```

```text
fresh GET
Range: bytes=524288-
verify existing file
isolate partial
```

A 524,288-byte partial ends at zero-based index 524,287. Resume at the next index. A file of exactly the advertised length still needs integrity checks and a matching receipt.

Only run this planner after an authorized, successful HEAD response for the same resource. Preserve the partial until the following GET has been validated. A fresh GET here refers to retrieving an existing video.
