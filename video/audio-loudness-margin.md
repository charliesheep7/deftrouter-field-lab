# Can a simple gain change meet this ad’s loudness brief?

The measured Deftrouter soundtrack is −20.3 LUFS integrated with a true peak of −0.5 dBTP. Suppose a client requests −16 LUFS and a −1 dBTP ceiling. A plain 4.3 dB increase would put the projected peak at +3.8 dBTP, or 4.8 dB over the ceiling.

Use the FFmpeg EBU R128 meter with true-peak estimation enabled. Integrated loudness measures the whole programme. The highest reconstructed peak constrains the gain available before exceeding the client’s ceiling. The first pass measures the file. A second pass applies the estimated gain in floating point and sends the metered result to a null output. Neither pass saves a new mix.

*Measured 2026-12-27 UTC · Python 3.12.6 and FFmpeg 9.0.2 with true-peak support*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
import re, subprocess

p = subprocess.run([
    "ffmpeg", "-hide_banner", "-nostats", "-i", "Deft-Muse2.mp4",
    "-map", "0:a:0", "-af", "ebur128=peak=true:framelog=verbose",
    "-f", "null", "-"
], check=True, capture_output=True, text=True)
report = p.stderr.rsplit("Summary:", 1)[-1]
lufs = float(re.search(r"I:\s+([-\d.]+) LUFS", report).group(1))
peak = float(re.search(r"Peak:\s+([-\d.]+) dB", report).group(1))
goal, ceiling = -16.0, -1.0
gain = goal - lufs
safe = ceiling - peak
print(f"integrated {lufs:.1f} LUFS | true peak {peak:.1f} dBTP")
print(f"proposed gain {gain:+.1f} dB | projected true peak {peak+gain:+.1f} dBTP")
print(f"gain at peak ceiling {safe:+.1f} dB")
print(f"gap {gain-safe:.1f} dB")
assert gain > safe
args = list(p.args)
args[args.index("-af")+1] = f"volume={gain}dB:precision=float," + args[args.index("-af")+1]
second = subprocess.run(args,check=True,capture_output=True,text=True)
after = second.stderr.rsplit("Summary:",1)[-1]
result_i = float(re.search(r"I:\s+([-\d.]+) LUFS",after).group(1))
result_p = float(re.search(r"Peak:\s+([-\d.]+) dB",after).group(1))
print(f"meter after gain {result_i:.1f} LUFS | {result_p:+.1f} dBTP")
```

```text
integrated -20.3 LUFS | true peak -0.5 dBTP
proposed gain +4.3 dB | projected true peak +3.8 dBTP
gain at peak ceiling -0.5 dB
gap 4.8 dB
meter after gain -16.0 LUFS | +3.8 dBTP
```

## When to send a mix back

In the floating-point pass the meter reaches the requested loudness while overshooting the peak ceiling. A floating-point meter can report peaks above full scale. A fixed-point export may clip them. At this peak ceiling the largest constant gain change would actually be a 0.5 dB reduction. Ask for a mix with lower peaks relative to its integrated loudness, or discuss the loudness brief. Recheck the finished encoded file for both values.

The two requested levels are illustrative, with no implied platform standard. The gain calculation is a first-order projection from rounded meter readings. Processing, gating and re-encoding can change the outcome. This test makes no judgment about whether the ad sounds good.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [FFmpeg EBU R128 scanner](https://ffmpeg.org/ffmpeg-filters.html#ebur128-1)
