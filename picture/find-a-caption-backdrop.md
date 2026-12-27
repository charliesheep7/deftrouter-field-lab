# Where is there room for light captions across three product shots?

A white caption that survives one shot can disappear against the next. In [Deftrouter’s macro shot](https://deftrouter.com/tools/product-photo-video-ad#detail), the upper sample band is typically **78 grayscale levels brighter** than the lower band. During the opening, the paired gap is just 12 levels.

Compare candidate caption zones on the finished picture before choosing a single text treatment for the entire spot.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Select three 1.5-second windows away from the main transitions. For each frame, calculate a median grayscale value in an upper and a lower rectangle. The rectangles have identical dimensions. Subtract lower from upper within each frame before taking the median difference across time.

This paired statistic can differ from subtracting the two column medians because the extrema need not occur together.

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

measurements = []
for i, image in frames():
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    upper = gray[80:420, 80:640]
    lower = gray[860:1200, 80:640]
    measurements.append([np.median(upper), np.median(lower)])

for name, a, b in [("opening", 12, 48), ("detail", 78, 114), ("offer", 168, 204)]:
    section = np.asarray(measurements[a:b])
    upper, lower = np.median(section, axis=0)
    gap = np.median(section[:, 0] - section[:, 1])
    print(f"{name} | upper {upper:.1f} | lower {lower:.1f} | "
          f"paired difference {gap:+.1f}")
```

```text
opening | upper 171.0 | lower 159.0 | paired difference +12.0
detail | upper 146.5 | lower 74.5 | paired difference +78.0
offer | upper 169.0 | lower 132.0 | paired difference +37.0
```

## What to do with the number

Inspect the lower part of the detail shot as the first candidate for light copy. The opening has less separation between the zones, so a localized shadow or a different position may help. Compare the final title treatment against the upper orange background separately.

This measurement includes the existing text and the dark gradient behind the feature copy. It describes the finished composite. A designer planning a fresh layout should repeat it on a clean plate and check local character contrast. A median can hide a bright droplet directly behind a word.
