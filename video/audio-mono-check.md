# Where does a one-second mono check miss the biggest drop?

Averaging the two channels in the Deftrouter ad reduces mean power by 1.77 dB overall. Of the nine blocks aligned to whole seconds, 4–5 seconds has the biggest drop at 3.26 dB. Move that window one sample at a time and the largest drop is 3.70 dB, starting about 555 ms later.

For a single-speaker preview, compare the power of the arithmetic mono mix with the average of the two channel powers. Identical left and right samples give zero change. Opposing samples can cancel. The first metric is the normalized dot product across both channels.

*Measured 2026-12-27 UTC · Python 3.12.6 and FFmpeg 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
import array, math, subprocess, sys

raw = subprocess.check_output([
    "ffmpeg", "-v", "error", "-i", "Deft-Muse2.mp4",
    "-map", "0:a:0", "-f", "f32le", "-"
])
x = array.array("f", raw)
if sys.byteorder != "little":
    x.byteswap()
left, right = x[::2], x[1::2]
assert len(left) == len(right) == 432000
def measure(l, r):
    a = sum(v*v for v in l)
    b = sum(v*v for v in r)
    cross = sum(x*y for x,y in zip(l, r))
    similarity = cross / math.sqrt(a*b)
    mono = sum(((x+y)/2)**2 for x,y in zip(l, r))
    return similarity, 10*math.log10(mono/((a+b)/2))
corr, loss = measure(left, right)
print(f"channel similarity {corr:.3f} | fold-down change {loss:+.2f} dB")
for start in range(0, len(left), 48000):
    _, loss = measure(left[start:start+48000], right[start:start+48000])
    print(f"{start//48000}-{start//48000+1} s | {loss:+.2f} dB")
    assert loss <= 1e-8

# Keep a rolling sum of powers for all 384,001 one-second windows.
width = 48000
power = [(((l+r)/2)**2, (l*l+r*r)/2) for l,r in zip(left,right)]
mono = sum(m for m,_ in power[:width])
reference = sum(r for _,r in power[:width])
best = (mono / reference, 0)
for i in range(width,len(power)):
    mono += power[i][0] - power[i-width][0]
    reference += power[i][1] - power[i-width][1]
    best = min(best, (mono/reference, i+1-width))
ratio, index = best
print(f"sliding window | sample {index} | start {index/width:.5f} s | {10*math.log10(ratio):+.2f} dB")
```

```text
channel similarity 0.330 | fold-down change -1.77 dB
0-1 s | -0.08 dB
1-2 s | -0.35 dB
2-3 s | -2.66 dB
3-4 s | -1.55 dB
4-5 s | -3.26 dB
5-6 s | -2.80 dB
6-7 s | -0.94 dB
7-8 s | -0.03 dB
8-9 s | -0.04 dB
sliding window | sample 218663 | start 4.55548 s | -3.70 dB
```

## Where to listen first

Compare the original and mono versions from 4.55 to 5.56 seconds, then listen from 7 to 8 seconds as a control. The second window changes by just 0.03 dB. If a product cue disappears in mono, ask the mixer to examine its stereo placement before increasing the entire track.

This experiment uses equal left and right weights on decoded samples. It assumes nonzero energy in both channels and in each mono window. For other files, handle silent sections and exact cancellation separately before taking a logarithm or dividing. A particular phone, player or accessibility setting may mix channels differently. The calculation measures energy, so use a listening test to decide whether a message or sound was actually lost.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [FFmpeg audio decoding](https://ffmpeg.org/ffmpeg.html) · [FFmpeg audio mixing filters](https://ffmpeg.org/ffmpeg-filters.html#pan)
