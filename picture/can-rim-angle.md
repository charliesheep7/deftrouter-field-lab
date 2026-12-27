# Did the product straighten between the splash and the offer?

The printed label contains decorative lettering, so estimating rotation from text alone can be misleading. The bright upper rim of the can gives a separate geometric cue. In [Deftrouter’s product ad](https://deftrouter.com/tools/product-photo-video-ad#example), the opening rim slopes by **about 13° to 14°**. By the offer it looks nearly level. A one-degree tolerance would be fragile here.

This is a two-dimensional image measurement. It captures the visual change an editor sees in the frame.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

In each sample, choose a horizontal strip around the metal rim. Track the brightest point in each column, keep bright candidates, fit a straight line and iteratively reject points farther than six pixels from it. Image y increases downward, so a positive angle slopes toward the lower right.

The opening and offer use different vertical search positions because the product moves in the composition.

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

slopes = []
for i, image in frames():
    if i not in [12, 24, 36, 48, 180, 204]:
        continue
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    top = 225 if i < 60 else 390
    strip = gray[top:top + 150, 295:495]
    columns = np.arange(strip.shape[1])
    # Estimate a bright rim and drop conspicuous outliers.
    points = strip.argmax(axis=0)
    keep = strip.max(axis=0) > 205
    for _ in range(3):
        assert keep.sum() >= 80
        m, b = np.polyfit(columns[keep], points[keep], 1)
        keep &= np.abs(points - (m * columns + b)) <= 6
    # Fit once more on the same points counted in the output.
    assert keep.sum() >= 80
    m, b = np.polyfit(columns[keep], points[keep], 1)
    angle = np.degrees(np.arctan(m))
    slopes.append(angle)
    print(f"{i} | {angle:+.1f} degrees | inliers {keep.sum()}/200")
```

```text
12 | +12.9 degrees | inliers 166/200
24 | +14.3 degrees | inliers 177/200
36 | +13.4 degrees | inliers 196/200
48 | +13.9 degrees | inliers 191/200
180 | +0.9 degrees | inliers 96/200
204 | +0.4 degrees | inliers 94/200
```

## When to trust the result

The lower inlier counts in the final two rows warrant a closer look. Inspect those positions in the [offer still](https://deftrouter.com/tools/product-photo-video-ad/media/offer.jpg) before using the slope in an automated composition check. Repeat frame 180 using columns 285:485, 295:495 and 305:505. Shifting the strip ten pixels each way gives +0.36°, +0.91° and +1.33°. Which side of a 1° cutoff the same frame lands on depends on where you start the measurement. The larger change from the opening still holds.

A curved rim is not a perfect line, and a bright splash can win the column search. Treat the measurement as a cue for visual alignment. It cannot recover a three-dimensional camera pose or prove that the can itself rotated.
