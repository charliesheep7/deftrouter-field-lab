# How rounding frame durations can add 72 ms of caption drift

The Deftrouter sample has 216 consecutive frames. Every one occupies exactly 1/24 second. A caption exporter that rounds each frame to 42 milliseconds and then adds those intervals places the end at 9,072 ms. The file ends at 9,000 ms.

The drift here is a simulated export error. No subtitle file was inspected. Before blaming the captions, inspect decoded presentation timestamps. The script verifies the spacing and duration of every frame against the advertised rate. Then it compares two ways to produce integer millisecond boundaries for an overlay editor.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
from fractions import Fraction
import json, subprocess

d = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json", "-select_streams", "v:0",
    "-show_entries", "frame=pts,duration:stream=time_base,avg_frame_rate",
    "Deft-Muse2.mp4"
]))
frames = d["frames"]
video = d["streams"][0]
tick = Fraction(video["time_base"])
step = 1 / Fraction(video["avg_frame_rate"])
assert len(frames) == 216
for i, f in enumerate(frames):
    assert f["pts"] * tick == i * step
    assert f["duration"] * tick == step
print("verified frames", len(frames), "seconds each", step)
edges = [round(i * step * 1000) for i in range(len(frames)+1)]
lengths = [b-a for a,b in zip(edges, edges[1:])]
for value in sorted(set(lengths)):
    print(value, "ms slots", lengths.count(value))
print("first six slots", *lengths[:6])
print("accumulating rounded durations", len(frames) * round(step * 1000), "ms")
print("rounding absolute boundaries", sum(lengths), "ms")
assert sum(lengths) == 9000
```

```text
verified frames 216 seconds each 1/24
41 ms slots 72
42 ms slots 144
first six slots 42 41 42 42 41 42
accumulating rounded durations 9072 ms
rounding absolute boundaries 9000 ms
```

## Keeping captions on the same clock

Compute each cue boundary from its absolute frame number and the original time base. The first six intervals here are 42, 41, 42, 42, 41 and 42 ms. Two consecutive 42 ms slots are correct at the join between three-frame groups. The short intervals compensate for the extra fraction in the long ones.

An average of 24 fps alone cannot prove this cadence. For variable frame rate footage, derive each boundary directly from its presentation timestamp and use the last frame’s duration for the final edge. Caption reading speed still needs a separate editorial check.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe frame inspection](https://ffmpeg.org/ffprobe.html) · [Python Fraction](https://docs.python.org/3/library/fractions.html)
