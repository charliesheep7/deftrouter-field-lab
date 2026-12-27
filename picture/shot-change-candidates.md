# Where did the two transitions actually land in a nine-second Muse ad?

The [Deftrouter storyboard](https://deftrouter.com/tools/product-photo-video-ad/storyboard.csv) budgets 2.6 seconds for the opening and 3 seconds for the product detail. At a 0.10 threshold, the two clusters of color changes peak at **2.875 s** and **5.375 s**. A rigid edit at the planned times could miss the visible change by several frames.

These are transition candidates. A rapid zoom, a wipe and a cut can all trigger the same measurement.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Shrink each frame to 180 × 320. Count pixels in 18 hue bins and eight saturation bins. Half the sum of absolute differences between consecutive normalized histograms gives a score from zero to one. Each peak refers to the later frame in a pair.

Group hits separated by at most four frames so a multi-frame transition appears as one review window. Run two thresholds to see which candidates depend on the sensitivity setting.

```python
import cv2 as cv
import numpy as np

cap = cv.VideoCapture("Deft-Muse2.mp4")
assert cap.isOpened() and cap.get(cv.CAP_PROP_FPS) == 24

def frames():
    for i in range(216):
        ok, frame = cap.read()
        assert ok and frame.shape == (1280, 720, 3)
        yield i, frame
    assert not cap.read()[0]
    cap.release()

histograms = []
for i, frame in frames():
    small = cv.resize(frame, (180, 320), interpolation=cv.INTER_AREA)
    hsv = cv.cvtColor(small, cv.COLOR_BGR2HSV)
    counts = cv.calcHist([hsv], [0, 1], None, [18, 8], [0, 180, 0, 256])
    histograms.append(counts.ravel() / counts.sum())

diff = np.abs(np.diff(histograms, axis=0)).sum(axis=1) / 2
for threshold in (0.10, 0.15):
    hits = np.flatnonzero(diff >= threshold) + 1
    groups = np.split(hits, np.where(np.diff(hits) > 4)[0] + 1)
    for group in groups:
        if group.size:
            peak = int(group[np.argmax(diff[group - 1])])
            print(f"{threshold:.2f} | {group[0]}–{group[-1]} | "
                  f"peak {peak} at {peak/24:.3f}s | {diff[peak-1]:.3f}")
```

```text
0.10 | 65–73 | peak 69 at 2.875s | 0.390
0.10 | 129–131 | peak 129 at 5.375s | 0.124
0.15 | 67–72 | peak 69 at 2.875s | 0.390
```

## What to scrub

At 0.10, review frames 65–73 and 129–131. At 0.15, only the first cluster survives. The second cluster peaks at frame 129, which ranks sixth among all 215 pairwise scores. The five larger scores belong to the first cluster. Picking the top two frames would flag 69 and 68, both within the same transition. Grouping nearby hits keeps the second cue visible at 0.10.

Use these spans when checking whether an on-screen benefit disappears before the offer arrives. Inspect the actual motion in the [three-shot breakdown](https://deftrouter.com/tools/product-photo-video-ad#example) before moving a cut. A histogram discards spatial position and ignores changes in brightness that preserve hue and saturation.
