# What happens when a preview requests only 1 KiB of a video?

On the Deftrouter review URL we requested bytes 0 through 1023. Our client received HTTP 200, no Content-Range header and 7,689,042 bytes of body data. That is the full nine-second MP4 for a probe that asked for 1 KiB.

A gallery can make this mistake once per card. Use an actual ranged GET and count the body bytes. A header-only request would miss the transfer cost. This test discards the body after download, so it can consume about 7.7 MB on the network.

*Measured 2026-12-27 UTC · Python 3.12.6 and curl on macOS*

This test contacts the [public sample](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) directly. Run it with a network connection.

```python
import re
import subprocess

url = "https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4"
reply = subprocess.check_output([
    "curl", "-q", "-sS", "--max-time", "45", "--range", "0-1023",
    "-D", "-", "-o", "/dev/null", "-w", "%{http_code} %{size_download}", url
]).decode("latin-1")
status, size = map(int, reply.splitlines()[-1].split())
field = re.search(r"(?im)^Content-Range:[ \t]*([^\r\n]+)", reply)
span = field.group(1).strip() if field else "absent"
print("status", status, "body bytes", size)
print("Content-Range", span)
assert status in (200, 206)
if status == 206:
    assert size == 1024 and span == "bytes 0-1023/7689042"
    print("requested slice returned")
else:
    assert size == 7_689_042
    print(f"full response = {size / 1024:.1f} times requested size")
```

```text
status 200 body bytes 7689042
Content-Range absent
full response = 7508.8 times requested size
```

## How to check a delivery fix

For this exact version of the sample, a successful partial response should report HTTP 206, a 1,024-byte body and the range bytes 0-1023/7689042. The script accepts that outcome too. A full response to an optional range request is valid HTTP behavior, but it changes the cost of probing dozens of clips.

This is a dated observation from one network path. Repeat it on the actual delivery hostname after cache or server changes. A browser may cancel or reuse a response, so use its network panel to measure bytes transferred by the real gallery before estimating savings.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [MDN on HTTP range requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests)
