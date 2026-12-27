# What happens when a preview requests only 1 KiB of a video?

On the Deftrouter review URL we requested bytes 0 through 1023. Our client received HTTP 200, no Content-Range header and 7,689,042 bytes of body data. That is the full nine-second MP4 for a probe that asked for 1 KiB.

A gallery can make this mistake once per card. Use an actual ranged GET and count the body bytes. A header-only request would miss the transfer cost. The example checks the returned bytes against the stored hashes for this exact version. This test discards the body after download, so it can consume about 7.7 MB on the network.

*Measured 2026-12-27 UTC · Python 3.12.6 and curl on macOS*

This test contacts the [public sample](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) directly. Run it with a network connection.

```python
from hashlib import sha256
import re, subprocess, tempfile

url = "https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4"
with tempfile.NamedTemporaryFile() as tmp:
    reply = subprocess.check_output([
        "curl", "-q", "-sS", "--max-time", "45", "--range", "0-1023",
        "-D", "-", "-o", tmp.name, "-w", "%{http_code} %{size_download}", url
    ]).decode("latin-1")
    body = tmp.read()
status, size = map(int, reply.splitlines()[-1].split())
field = re.search(r"(?im)^Content-Range:[ \t]*([^\r\n]+)", reply)
span = field.group(1).strip() if field else "absent"
print("status", status, "body bytes", size)
print("Content-Range", span)
prefix = "c6b3ff3915f11c7fce989971fe6b668fe24dbb37096355364cb5cf7a58777dcc"
whole = "69f3014e90233bce59a1d3b8e3bb5ff43189020321fccc802af45ef0053e9f16"
if size != len(body) or sha256(body[:1024]).hexdigest() != prefix:
    raise SystemExit("Unexpected body or a new version of the sample")
if status == 206 and size == 1024 and span == "bytes 0-1023/7689042":
    print("requested slice verified")
elif status == 200 and size == 7_689_042 and sha256(body).hexdigest() == whole:
    print(f"full response = {size / 1024:.1f} times requested size")
else:
    raise SystemExit("Response differs from both expected outcomes")
```

```text
status 200 body bytes 7689042
Content-Range absent
full response = 7508.8 times requested size
```

## How to check a delivery fix

For this exact version of the sample, a successful partial response should report HTTP 206, a 1,024-byte body and the range bytes 0-1023/7689042. The script accepts that outcome too. An HTTP status and byte count alone could also describe a different payload. The prefix hash makes that failure visible. A full response to an optional range request is valid HTTP behavior, but it changes the cost of probing dozens of clips.

This is a dated observation from one network path. Repeat it on the actual delivery hostname after cache or server changes. A browser may cancel or reuse a response, so use its network panel to measure bytes transferred by the real gallery before estimating savings.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [MDN on HTTP range requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests)
