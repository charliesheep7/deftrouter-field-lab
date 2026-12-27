# Check a short MP4 before publishing

[Deftrouter Field Lab](https://charliesheep7.github.io/deftrouter-field-lab/) · [Read the Python source](preflight.py)

One local JSON report answers three delivery questions. How far into this file is the first key video packet? Does rounding each packet duration introduce drift? Which rectangle survives a centered crop? The source clip stays on your computer.

Use Python 3.10 or newer and an up-to-date FFmpeg installation with `ffprobe` on your path. Save [preflight.py](https://raw.githubusercontent.com/charliesheep7/deftrouter-field-lab/main/preflight.py) and the [sample MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) in one folder. Review the script before you run it.

```sh
python3 preflight.py Deft-Muse2.mp4 --crop 4:5 --assume-square
```

For your own clip, omit `--assume-square` unless you know the intended pixel shape. The example was composed on a 720 × 1280 canvas for 9:16 display.

| Field | Measured on the sample | What to do with it |
| --- | ---: | --- |
| video_timeline_ms | 9000 | Use the video clock for final captions. |
| video_packets | 216 | Check timestamps before treating packets as frames. |
| first_key_packet_end_exclusive | 66007 | A 64 KiB prefix ends 471 bytes too early. The metadata must also be available. |
| round_each_duration_drift_ms | 72 | Round absolute caption boundaries and take their differences. |
| center_crop.top | 190 | Inspect the 190 discarded rows at each end. |
| center_crop.area_retained_pct | 70.31 | Check the actual lettering. On this example the crop retains [11.4% of the title ink](picture/center-crop-offer-loss.md). |

## Give a review agent a small task

Paste only the JSON into a chat or pass it to your existing review agent.

> Read this report as a local measurement. Flag any missing crop, discontinuous packet timestamps and potential drift. Compare the first key packet end with 65,536 bytes. Explain which finding needs visual inspection and which can be fixed in the caption export. Do not submit a render, upload the clip or guess how much text survived.

## Limits

This script reads the first video stream in a local short MP4 up to 200 MiB. It neither decodes imagery nor predicts sales. It rounds a hypothetical per-packet timeline to milliseconds. Missing timestamps prevent the check. Discontinuities suppress the drift estimate. Missing, rotated or non-square pixel metadata can suppress cropping. An MP4 can require additional data to begin playback. See the [prefix experiment](video/container-startup-prefix.md) for the separate movie-box check.

No API key, network requests, analytics or account are needed for the script. No open-source license is granted for the repository.
