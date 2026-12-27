# How much work does a thumbnail seek require?

At 1.000 seconds a thumbnail worker can start on the requested keyframe in the Deftrouter clip. At 1.950 seconds the nearest earlier keyframe starts a sequence of 23 video packets totaling 935,767 bytes. A small change in preview time can change the work substantially.

For a storyboard service, estimate how much compressed video lies between a useful entry point and the frame visible at a given time. This example verifies that the sample’s decode and presentation timestamps match, then locates the previous keyframe for each request.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
from bisect import bisect_right
from fractions import Fraction
import json, subprocess

d = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json", "-select_streams", "v:0",
    "-show_entries", "packet=pts,dts,flags,size,pos:stream=time_base", "Deft-Muse2.mp4"
]))
p = d["packets"]
tick = Fraction(d["streams"][0]["time_base"])
assert all(x["pts"] == x["dts"] == i for i,x in enumerate(p))
keys = [i for i,x in enumerate(p) if "K" in x["flags"]]
assert keys[0] == 0 and tick == Fraction(1, 24)
print("keyframe indices", *keys)
for mark in ["1.000", "1.950", "3.500", "8.990"]:
    target = Fraction(mark) // tick
    assert 0 <= target < len(p)
    start = keys[bisect_right(keys, target)-1]
    span = p[start:target+1]
    video_bytes = sum(int(x["size"]) for x in span)
    print(mark, "s | frame", target, "| decode", len(span), "| video bytes", video_bytes)
    if mark == "1.950":
        start_byte = int(p[start]["pos"])
        end_byte = int(p[target]["pos"]) + int(p[target]["size"])
        print(f"visible from {float(target*tick):.6f} to {float((target+1)*tick):.6f} s")
        print("contiguous span", end_byte-start_byte, "extra bytes", end_byte-start_byte-video_bytes)
print("worst preceding frames", max(b-a-1 for a,b in zip(keys, keys[1:]+[len(p)])))
```

```text
keyframe indices 0 24 48 72 96 120 144 168 192
1.000 s | frame 24 | decode 1 | video bytes 116364
1.950 s | frame 46 | decode 23 | video bytes 935767
visible from 1.916667 to 1.958333 s
contiguous span 948049 extra bytes 12282
3.500 s | frame 84 | decode 13 | video bytes 506436
8.990 s | frame 215 | decode 24 | video bytes 261702
worst preceding frames 23
```

## Choosing preview markers

At 1.950 seconds this calculation chooses frame 46, which is already visible. A service that chooses the first frame at or after the requested timestamp would select frame 47. Also, a single continuous read from the keyframe through frame 46 covers 948,049 bytes, including 12,282 bytes beyond the compressed video payload.

Use the whole-second keyframes when the thumbnail only needs to represent a scene. For a client note that points to an exact moment, retain the requested timestamp. If many notes fall within one second, a worker can decode that group once and keep several thumbnails.

The output counts compressed video packets including the target. Audio, container metadata, network overfetch and decoder caching can change the real cost. Other encodes can reorder frames or use different keyframe spacing, so the assertions deliberately stop on a different timing layout.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe packet flags](https://ffmpeg.org/ffprobe.html) · [FFmpeg seeking options](https://ffmpeg.org/ffmpeg.html)
