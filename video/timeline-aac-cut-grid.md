# Does a four-second cut land on both compressed packet grids?

At 4.000 seconds the Deftrouter sample has a video frame boundary. The nearest audio packet starts are 10.667 milliseconds on either side. Of the eight interior whole seconds in this clip, only 8.000 is also an AAC packet boundary.

Suppose an editor wants to split one ad into short variants by copying compressed packets. Compare the presentation times of both tracks as exact fractions. Round only when printing the result. The intersection reveals where a cut could start at the beginning of both packets.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
import json, subprocess
from fractions import Fraction

def boundaries(kind):
    d = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", kind, "-of", "json",
        "-show_entries", "packet=pts,flags:stream=time_base", "Deft-Muse2.mp4"
    ]))
    tick = Fraction(d["streams"][0]["time_base"])
    return {p["pts"] * tick for p in d["packets"] if p["pts"] >= 0}, {p["pts"] * tick for p in d["packets"] if "K" in p["flags"]}

video, keys = boundaries("v:0")
audio, _ = boundaries("a:0")
shared = sorted(video & audio)
print("shared packet starts in seconds", *(f"{float(t):.3f}" for t in shared))
for second in (1, 4, 8):
    assert second in video
    earlier = max(t for t in audio if t <= second)
    later = min(t for t in audio if t >= second)
    print(f"{second} s | previous {(earlier-second)*1000:+.3f} ms | next {(later-second)*1000:+.3f} ms")
assert set(range(1,9)) & set(shared) == {8}
cuts = sorted(t for t in keys & set(shared) if t > 0)
print("interior shared starts flagged as video keyframes", *(float(t) for t in cuts))
```

```text
shared packet starts in seconds 0.000 2.667 5.333 8.000
1 s | previous -18.667 ms | next +2.667 ms
4 s | previous -10.667 ms | next +10.667 ms
8 s | previous +0.000 ms | next +0.000 ms
interior shared starts flagged as video keyframes 8.0
```

## Why those times recur

The video frame lasts 2,000 audio samples at this file’s 48 kHz clock. Most AAC packets span 1,024 samples. Both grids meet every 128,000 samples, or 64 video frames and 125 AAC blocks. The display rounds the intermediate intersections to three decimal places.

The 2.667 and 5.333 second intersections both fall on video packets without keyframe flags. The only interior match carrying a video keyframe flag is at 8 seconds, leaving just one second of this ad after the cut.

For a frame-accurate four-second edit, work on decoded audio and handle the new boundary explicitly. Even a shared packet start still needs a suitable video random access point and correct audio priming. Check the finished join in a player before delivering.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe packet and time base fields](https://ffmpeg.org/ffprobe.html) · [FFmpeg stream copy](https://ffmpeg.org/ffmpeg.html#Streamcopy)
