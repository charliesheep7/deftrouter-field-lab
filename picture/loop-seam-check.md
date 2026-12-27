# Will the last frame jump when the ad repeats?

A product reel loops from a settled offer back to a moving can. To decide whether the join deserves a separate edit, compare the final-to-first jump with the ordinary changes inside the same video.

For the [Deftrouter nine-second example](https://deftrouter.com/tools/product-photo-video-ad#example), the loop boundary produces a larger grayscale difference than **98.6% of the 215 internal frame pairs**.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Reduce each frame to a 90 × 160 grayscale grid. Compute the mean absolute difference at corresponding positions. OpenCV’s absolute difference avoids unsigned subtraction wrapping around.

Retain only the first and previous images. Treat the final-to-first pair separately so it cannot influence the reference distribution.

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

def distance(a, b):
    return np.mean(cv.absdiff(a, b))

steps = []
for i, image in frames():
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    tiny = cv.resize(gray, (90, 160), interpolation=cv.INTER_AREA)
    if i == 0:
        first = tiny
    else:
        steps.append(distance(previous, tiny))
    previous = tiny

seam = distance(previous, first)
steps = np.array(steps)
print(f"ordinary median {np.median(steps):.2f}")
print(f"ordinary p95 {np.percentile(steps, 95):.2f}")
print(f"last to first {seam:.2f}")
print(f"larger than {np.mean(steps < seam):.1%} of within-clip steps")
```

```text
ordinary median 6.76
ordinary p95 23.54
last to first 35.26
larger than 98.6% of within-clip steps
```

## How to interpret the jump

The seam measures 35.26 on a zero-to-255 grayscale scale. The 95th percentile of changes within the clip is 23.54. If the brief calls for a continuous loop, review the boundary before approving the cut. If the brief calls for a clear reset to a new ad impression, a visible jump may be useful.

The three larger internal jumps all end at frames 67, 68 and 69. Those frames fall together in the first transition. The join is unusual enough to compare directly with a deliberate transition in the same clip. Repeating the test at 45 × 80 puts the seam above 211 of 215 steps. At 180 × 320 it exceeds 212, as it does at 90 × 160.

Typography changes contribute to the result. A similar brightness pattern can also hide a reversal in movement direction. Compare motion and copy across the join by eye. This statistic makes no prediction about retention.
