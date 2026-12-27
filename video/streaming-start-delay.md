# Why a 7 Mb/s connection can stall on a 6.83 Mb/s MP4

This nine-second Deftrouter clip averages 6.83 Mb/s including the container. On a simulated constant 7 Mb/s connection, starting playback immediately misses a packet deadline. The simplified model needs about 1.276 seconds of data in advance.

For each audio and video packet, find its last byte in a sequential download and the time it must reach the decoder. Subtract the decode timestamp from the transfer time. The largest positive difference sets the minimum startup buffer under these assumptions. Treat negative decode timestamps as due at playback start.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Save the [public review clip](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` and run this script in the same folder.

```python
import subprocess, json
from fractions import Fraction

d = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json", "-show_entries",
    "stream=index,time_base:packet=stream_index,dts,pos,size",
    "Deft-Muse2.mp4"
]))
tick = {s["index"]: Fraction(s["time_base"]) for s in d["streams"]}
need = {}
for p in d["packets"]:
    t = max(0, p["dts"] * tick[p["stream_index"]])
    end = int(p["pos"]) + int(p["size"])
    need[t] = max(need.get(t, 0), end)
assert min(need) == 0 and max(need.values()) == 7_689_042
for mbps in (4, 7, 10):
    bps = mbps * 1_000_000
    # A prefix ending at byte count n takes 8*n/bps seconds.
    lag, when = max((8 * n / bps - float(t), t) for t, n in need.items())
    delay = max(lag, 0)
    assert all(8*n <= (delay + float(t) + 1e-8) * bps for t,n in need.items())
    print(f"{mbps} Mb/s | delay {delay:.3f} s | binding deadline {float(when):.3f} s")
```

```text
4 Mb/s | delay 7.205 s | binding deadline 7.147 s
7 Mb/s | delay 1.276 s | binding deadline 4.075 s
10 Mb/s | delay 0.272 s | binding deadline 1.003 s
```

## Where the buffer matters

At 7 Mb/s the tightest deadline comes about 4.075 seconds into playback. Even a player that fetches the first frame quickly can run out of bytes there. If your design calls for a subsecond start, compare a smaller preview encode with the full master at that point.

These delays come from a simulation. The calculation assumes a cold sequential fetch at constant payload speed, instant decoding and no latency or jitter. A browser that waits for the whole file will have a different startup time. Verify with throttled playback on the target device.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe packet positions and timestamps](https://ffmpeg.org/ffprobe.html) · [Python rational arithmetic](https://docs.python.org/3/library/fractions.html)
