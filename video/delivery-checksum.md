# How to prove a client downloaded the approved MP4

Two files named Deft-Muse2.mp4 can have the same duration and byte count while carrying different content. We compared the original Deftrouter review export with a fresh public download. Both were 7,689,042 bytes and had the SHA-256 digest printed below.

For a campaign handoff, save a fingerprint of the approved export alongside the review record. Ask the receiving team to run the same check after a file transfer. The final three lines simulate a one-byte change entirely in memory.

*Measured 2026-12-27 UTC · Python 3.12.6*

Save the [public review clip](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` and run this script in the same folder.

```python
from hashlib import sha256
from pathlib import Path

media = Path("Deft-Muse2.mp4")
expected = "69f3014e90233bce59a1d3b8e3bb5ff43189020321fccc802af45ef0053e9f16"
digest = sha256()
size = 0
with media.open("rb") as source:
    for chunk in iter(lambda: source.read(65536), b""):
        size += len(chunk)
        digest.update(chunk)
print("bytes", size)
print("sha256", digest.hexdigest())
assert size == 7_689_042 and digest.hexdigest() == expected
print("matches the reference export")
# Show why checking only the length misses a same-size edit.
test = bytearray(media.read_bytes())
test[-1] ^= 1
assert len(test) == size and sha256(test).hexdigest() != expected
print("same-size edit detected in memory")
```

```text
bytes 7689042
sha256 69f3014e90233bce59a1d3b8e3bb5ff43189020321fccc802af45ef0053e9f16
matches the reference export
same-size edit detected in memory
```

## What to do with a mismatch

If the byte count differs, check for a partial download or a different export first. If only the digest differs, keep both versions and check whether the delivery service repackaged the MP4 or changed its metadata. A harmless metadata change can also change the digest.

This check establishes byte identity against a trusted reference. It cannot establish authorship, quality or the right to redistribute an asset. If the public example is updated, the stored digest intentionally stops matching.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [Python hashlib](https://docs.python.org/3/library/hashlib.html)
