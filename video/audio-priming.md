# Why 423 AAC packets still fit exactly nine seconds

Counting 423 AAC packets at 1,024 samples each suggests 433,152 samples per channel. The decoded Deftrouter soundtrack contains 432,000. At 48 kHz the difference is 24 milliseconds, enough to confuse an automated duration check.

Inspect the trim information on the encoded packets alongside a real decode. This sample has 1,024 priming samples at the start and 128 excess samples at the end. The first timestamp is negative. The last packet’s presentation duration is already shortened to 896 samples.

*Measured 2026-12-27 UTC · Python 3.12.6, ffprobe and FFmpeg 9.0.2*

Save the [public review clip](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` and run this script in the same folder.

```python
from collections import Counter
import json, subprocess

f = "Deft-Muse2.mp4"
d = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-select_streams", "a:0", "-of", "json",
    "-show_packets", "-show_streams", f
]))
s = d["streams"][0]
p = d["packets"]
assert s["time_base"] == "1/48000" and s["channels"] == 2
skip = sum(x.get("skip_samples", 0) for q in p for x in q.get("side_data_list", []))
tail = sum(x.get("discard_padding", 0) for q in p for x in q.get("side_data_list", []))
block = Counter(q["duration"] for q in p).most_common(1)[0][0]
raw = subprocess.check_output([
    "ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "s16le", "-"
])
decoded, remainder = divmod(len(raw), 2 * s["channels"])
assert remainder == 0 and p[0]["pts"] == -skip
print("packets", len(p), "nominal samples each", block)
print("skip at start", skip, "discard at end", tail)
print("last packet duration", p[-1]["duration"])
print("decoded samples per channel", decoded)
assert len(p) * block - skip - tail == decoded == s["duration_ts"]
assert p[-1]["pts"] + p[-1]["duration"] == decoded
```

```text
packets 423 nominal samples each 1024
skip at start 1024 discard at end 128
last packet duration 896
decoded samples per channel 432000
```

## What a duration validator should compare

The two paths agree. Starting from nominal block capacity, subtract the leading and trailing allowances once. Starting from timestamps, add the last packet’s already adjusted duration to its start. Compare both with the decoded count per channel.

A validator that subtracts the 128 samples again from the shortened packet duration would cut valid audio. Other AAC containers or decoder versions may express this information differently. Keep a real decoded count as a cross-check and investigate a discrepancy before moving the soundtrack.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe packet inspection](https://ffmpeg.org/ffprobe.html) · [FFmpeg decoding and stream selection](https://ffmpeg.org/ffmpeg.html)
