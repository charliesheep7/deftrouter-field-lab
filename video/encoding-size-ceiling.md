# Would dropping audio fit a nine-second ad under 7 MB?

The video track alone in this Deftrouter export takes 7,467,504 bytes. Removing every audio packet would still leave the file about 0.47 MB over a hypothetical 7,000,000-byte upload cap. The soundtrack is a poor place to start cutting.

Add up the compressed packet sizes for each stream, then subtract them from the container length. For a first encoding pass, preserve the audio budget and the remaining container bytes. Reserve a further 2% of the cap for size variation before dividing by duration.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Save the [public review clip](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` and run this script in the same folder.

```python
import subprocess, json
from pathlib import Path
from collections import Counter
from fractions import Fraction

f = Path("Deft-Muse2.mp4")
data = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json",
    "-show_entries", "packet=codec_type,size:format=duration", str(f)
]))
payload = Counter()
for p in data["packets"]:
    payload[p["codec_type"]] += int(p["size"])
assert set(payload) == {"audio", "video"}
duration = Fraction(data["format"]["duration"])
file_bytes = f.stat().st_size
other = file_bytes - sum(payload.values())
assert duration == 9 and other > 0
print("video", payload["video"], "audio", payload["audio"], "other", other)
cap = 7_000_000
print("bytes over cap", file_bytes - cap)
print("bytes over cap even without audio", file_bytes - payload["audio"] - cap)
# Reserve 2% of the cap for size variation.
available = cap * 98 // 100 - payload["audio"] - other
target_kbps = int(available * 8 / duration / 1000)
print("target video kb/s", target_kbps)
assert target_kbps * 1000 * duration / 8 <= available
```

```text
video 7467504 audio 217513 other 4025
bytes over cap 689042
bytes over cap even without audio 471529
target video kb/s 5900
```

## An export setting to try

For this example the starting video bitrate is 5,900 kb/s. Keep the audio and compare the new encode with the approved master, especially at the most detailed shot. Measure the actual file before submitting. A codec target does not enforce an exact final size.

The ceiling and 2% reserve are example choices. Check whether the platform counts decimal MB or binary MiB. A seven-MiB limit would allow 7,340,032 bytes and still fall short of the video payload alone. Remuxing may also change the container overhead.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [ffprobe stream and packet inspection](https://ffmpeg.org/ffprobe.html)
