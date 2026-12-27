# Are thin black bars hiding inside a vertical product ad?

A vertical file can still contain baked-in horizontal or vertical bars. A few black pixels on the edge may simply be the product shadow. A useful detector checks how far dark lines extend along an edge and how long they persist.

All four edges in [Deftrouter’s completed sample](https://deftrouter.com/tools/product-photo-video-ad#sample-evidence) measure **zero persistent black pixels of bar thickness** under the rule below.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Classify a row or column as dark when at least 98% of its grayscale values are 16 or less. Require that condition in at least 95% of frames. Starting at the outside edge, count consecutive lines that pass.

The two assertions exercise the detector using an eight-row synthetic strip in the measurement array. They leave the original video untouched.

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

rows, columns = [], []
for _, image in frames():
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    near_black = gray <= 16
    rows.append(np.mean(near_black, axis=1))
    columns.append(np.mean(near_black, axis=0))

def persistent(edge):
    fraction = np.mean(edge >= 0.98, axis=0)
    return int(np.cumprod(fraction >= 0.95).sum())

rows, columns = np.asarray(rows), np.asarray(columns)
for label, edge in [("top", rows), ("bottom", rows[:, ::-1]),
                    ("left", columns), ("right", columns[:, ::-1])]:
    print(f"{label} | bar {persistent(edge)} px | "
          f"peak dark share in first 12 lines {edge[:, :12].max():.1%}")

probe = rows.copy()
probe[:, :8] = 1
assert persistent(probe) == 8
probe[:10, :8] = 0
assert persistent(probe) == 8
probe[:11, :8] = 0
assert persistent(probe) == 0
probe[:24, :8] = 0
assert persistent(probe) == 0
```

```text
top | bar 0 px | peak dark share in first 12 lines 3.9%
bottom | bar 0 px | peak dark share in first 12 lines 1.5%
left | bar 0 px | peak dark share in first 12 lines 5.5%
right | bar 0 px | peak dark share in first 12 lines 0.0%
```

## Why the time condition matters

The left edge reaches a 5.5% dark share in a single inspected column. Even that peak is far below the 98% line threshold. The artificial eight-row bar passes when present throughout the clip and fails when missing for its first second.

There is a sharper boundary for a short insert. With 216 frames, the rule needs at least 206 hits per line. Set the first ten frames of the artificial strip to zero and the detector still reports eight rows. Set eleven to zero and the whole bar disappears from the result. A 24-frame insert would never clear that 206-frame requirement.

The detector is specific to near-black, full-length borders. It can miss colored padding, blurred side fills, temporary letterboxing or bars covered by titles. A short inserted bar needs its own review window.
