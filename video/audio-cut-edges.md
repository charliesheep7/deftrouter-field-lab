# Will an ad loop click or simply restart too abruptly?

In the Deftrouter sample, the jump from the last decoded sample back to the first is smaller than the median adjacent change in each channel. Yet the opening quarter-second carries 27.5 dB more average energy than the closing quarter-second. A loop can draw attention even with a small sample discontinuity.

For a looping display, test two different time scales. Compare the sample jump across the seam with all the internal steps in that channel. Then calculate stereo RMS over the first and last 10, 50 and 250 milliseconds. A full-scale constant signal would read 0 dBFS in this convention.

*Measured 2026-12-27 UTC · Python 3.12.6 and FFmpeg 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
import array, math, subprocess, sys

pcm = subprocess.check_output([
    "ffmpeg", "-v", "error", "-i", "Deft-Muse2.mp4",
    "-map", "0:a:0", "-f", "f32le", "-"
])
samples = array.array("f", pcm)
if sys.byteorder != "little":
    samples.byteswap()
assert len(samples) == 2 * 48000 * 9
def energy(x):
    return 10 * math.log10(max(1e-12, sum(y*y for y in x)/len(x)))
for ms in (10, 50, 250):
    count = 2 * 48 * ms
    head = energy(samples[:count])
    tail = energy(samples[-count:])
    print(f"{ms} ms | start {head:.1f} | end {tail:.1f} dBFS RMS")
for ms in range(0,250,50):
    level = energy(samples[ms*96:(ms+50)*96])
    print(f"{ms}–{ms+50} ms | {level:.1f} dBFS RMS")
for index, name in enumerate(("left", "right")):
    x = samples[index::2]
    jump = abs(x[-1] - x[0])
    ranks = sum(abs(b-a) <= jump for a,b in zip(x,x[1:]))
    print(f"{name} | wrap step {jump:.5f} | percentile {100*ranks/(len(x)-1):.2f}")
```

```text
10 ms | start -65.1 | end -54.7 dBFS RMS
50 ms | start -46.7 | end -52.0 dBFS RMS
250 ms | start -22.3 | end -49.8 dBFS RMS
0–50 ms | -46.7 dBFS RMS
50–100 ms | -40.0 dBFS RMS
100–150 ms | -32.4 dBFS RMS
150–200 ms | -24.3 dBFS RMS
200–250 ms | -16.0 dBFS RMS
left | wrap step 0.00109 | percentile 45.86
right | wrap step 0.00119 | percentile 48.07
```

## Choosing a loop review

Start by playing the final half-second and the first half-second together. Listen for a sudden return of energy as well as a short click. The first five adjacent 50 ms windows climb from −46.7 to −16.0 dBFS RMS. If the restart becomes noticeable near the end of that climb, review the envelope across the first quarter-second.

The step percentile ranks a single jump against this clip’s own sample differences. It cannot prove that a click is inaudible. Player gaps, additional encoding and a display’s speakers can all affect what the audience hears. Test repeated playback on the actual display.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [FFmpeg decoding](https://ffmpeg.org/ffmpeg.html) · [Python typed arrays](https://docs.python.org/3/library/array.html)
