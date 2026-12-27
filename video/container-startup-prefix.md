# How far into an MP4 is the first complete video packet?

The first 66,007 bytes of the Deftrouter product-ad sample include the movie metadata and the entire first video keyframe packet. That is 0.86% of the file. A 64 KiB read ends 471 bytes too early.

If a preview feels slow, inspect the file layout before repackaging the video. The MP4 movie box holds track information. In this example it ends before the media data box begins. We also use ffprobe to find where the first video packet actually ends because some audio data comes first.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
from pathlib import Path
import struct, subprocess, json

f = Path("Deft-Muse2.mp4")
eof = f.stat().st_size
boxes = {}
with f.open("rb") as src:
    while src.tell() < eof:
        offset = src.tell()
        size, tag = struct.unpack(">I4s", src.read(8))
        if size == 1:
            size = int.from_bytes(src.read(8), "big")
        elif size == 0:
            size = eof - offset
        assert src.tell() <= offset + size <= eof
        boxes[tag] = (offset, offset + size)
        print(tag.decode(), "offset", offset, "bytes", size)
        src.seek(offset + size)
assert boxes[b"moov"][1] <= boxes[b"mdat"][0]
packets = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json", "-show_entries",
    "packet=codec_type,flags,pos,size", str(f)
]))["packets"]
first = next(p for p in packets if p["codec_type"] == "video")
assert "K" in first["flags"]
end = int(first["pos"]) + int(first["size"])
print("prefix through first video packet", end, "bytes")
print(f"{100 * end / eof:.2f}% of file")
second = [p for p in packets if p["codec_type"]=="video"][1]
through_two = int(second["pos"]) + int(second["size"])
for kib in (64,96,128):
    limit = kib * 1024
    print(f"{kib} KiB | margin for one {limit-end:+d} | for two {limit-through_two:+d}")
```

```text
ftyp offset 0 bytes 28
moov offset 28 bytes 3989
mdat offset 4017 bytes 7685025
prefix through first video packet 66007 bytes
0.86% of file
64 KiB | margin for one -471 | for two -46189
96 KiB | margin for one +32297 | for two -13421
128 KiB | margin for one +65065 | for two +19347
```

## Planning an initial read

A client that can read arbitrary prefixes could try a 96 KiB window for this specific export. That leaves 32,297 bytes beyond the first packet. If the player needs two complete packets, the same window falls short by 13,421 bytes. A 128 KiB prefix includes both. A zero-based HTTP byte range through the first packet ends at 66006 inclusive. A second asset can put that packet somewhere else, so derive the window from a representative set before adopting a fixed size.

The calculation assumes this ordinary MP4 with one movie box and one media data box. It establishes availability of encoded bytes. Player buffering, decoder startup and HTTP range behavior still determine when a frame appears.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [FFmpeg on MP4 layout and faststart](https://ffmpeg.org/ffmpeg-formats.html#mov_002c-mp4_002c-ismv) · [ffprobe packet fields](https://ffmpeg.org/ffprobe.html)
