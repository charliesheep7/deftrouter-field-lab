# Why a 7 Mb/s connection can stall on a 6.83 Mb/s MP4

This nine-second Deftrouter clip averages 6.83 Mb/s including the container. On a simulated constant 7 Mb/s connection, starting playback immediately misses a packet deadline. The limiting packet is audio. The model needs about 1,276.048 ms of advance downloading, so a timer set in whole milliseconds must round up to 1,277 ms.

For each audio and video packet, find its last byte in a sequential download and the time it must reach the decoder. Subtract the decode timestamp from the transfer time. The largest positive difference sets the minimum startup buffer under these assumptions. Treat negative decode timestamps as due at playback start.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
import subprocess, json
from fractions import Fraction

d = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json", "-show_entries",
    "stream=index,time_base:packet=stream_index,codec_type,dts,pos,size",
    "Deft-Muse2.mp4"
]))
tick = {s["index"]: Fraction(s["time_base"]) for s in d["streams"]}
need = {}
kind = {}
for p in d["packets"]:
    t = max(0, p["dts"] * tick[p["stream_index"]])
    end = int(p["pos"]) + int(p["size"])
    need[t] = max(need.get(t, 0), end)
    kind[t, end] = p["codec_type"]
assert min(need) == 0 and max(need.values()) == 7_689_042
for mbps in (4, 7, 10):
    bps = mbps * 1_000_000
    # A prefix ending at byte count n takes 8*n/bps seconds.
    lag, when = max((Fraction(8 * n, bps) - t, t) for t,n in need.items())
    delay = max(lag, 0)
    assert all(8*n <= (delay + float(t) + 1e-8) * bps for t,n in need.items())
    ms = -(-delay * 1000 // 1)
    print(f"{mbps} Mb/s | wait {ms} ms | deadline {float(when):.6f} s")
    if mbps == 7:
        end = need[when]
        shortage = 8 * end - (when + Fraction(ms-1,1000)) * bps
        print(f"packet {kind[when,end]} | prefix {end} | one ms earlier misses by {float(shortage/8):.2f} bytes")
```

```text
4 Mb/s | wait 7205 ms | deadline 7.146667 s
7 Mb/s | wait 1277 ms | deadline 4.074667 s
packet audio | prefix 4681875 | one ms earlier misses by 41.67 bytes
10 Mb/s | wait 273 ms | deadline 1.002667 s
```

## Where the buffer matters

At 7 Mb/s the tightest deadline comes about 4.075 seconds into playback. The audio packet ends at a prefix of 4,681,875 bytes. At 1,276 ms of initial buffering the model is still about 42 bytes short. That is why rounding the wait to the nearest millisecond fails here. If your design calls for a subsecond start, compare a smaller preview encode with the full master at that point.

These delays come from a simulation. This file places the movie index before its media bytes. The calculation assumes a cold sequential fetch at constant payload speed, instant decoding and no latency or jitter. A browser that waits for the whole file will have a different startup time. Verify with throttled playback on the target device.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe packet positions and timestamps](https://ffmpeg.org/ffprobe.html) · [Python rational arithmetic](https://docs.python.org/3/library/fractions.html)
