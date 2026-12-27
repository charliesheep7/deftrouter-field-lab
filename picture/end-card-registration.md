# The last 54 frames hold the offer. Has the can stopped moving?

[Deftrouter’s sample notes](https://deftrouter.com/tools/product-photo-video-ad#sample-evidence) describe a button at full opacity for the last 54 frames. An editor adding a label callout might assume that the product is already stationary. In those frames, a patch around the can’s printed label shifts **19 pixels horizontally** relative to its initial position.

This check tracks a patch on the package independently of the text above it.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Use frame 162 as the template. Search for the same patch in the following frames within a 40-pixel margin on all sides. Record the best integer offset using normalized cross-correlation. The search window excludes the call-to-action overlay.

The final check asks whether the last second has a smaller displacement range than the full 2.25-second interval.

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
    if i < 162:
        continue
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    if i == 162:
        patch = gray[565:865, 211:509].copy()
    area = gray[525:905, 171:549]
    scores = cv.matchTemplate(area, patch, cv.TM_CCOEFF_NORMED)
    _, quality, _, (x, y) = cv.minMaxLoc(scores)
    measurements.append((x - 40, y - 40, quality))

x, y, fit = np.asarray(measurements).T
print("frames", len(fit))
print("x range", int(x.min()), int(x.max()))
print("y range", int(y.min()), int(y.max()))
print(f"lowest match {fit.min():.3f}")
print("x every 0.5 s", x[::12].astype(int).tolist())
print("last 24 frames, x span", int(np.ptp(x[-24:])))
```

```text
frames 54
x range 0 19
y range 0 0
lowest match 0.894
x every 0.5 s [0, 13, 18, 19, 19]
last 24 frames, x span 0
```

## Where a fixed callout might work

The horizontal offset reaches 13 pixels by the second half-second sample and 19 pixels by the fourth. In the last 24 frames, the best horizontal match stays at one integer position. Try anchoring a static label pointer only during that shorter interval. For earlier frames, inspect a tracked placement.

What if the chosen patch includes too much background? Inset the patch and its search rectangle by 30 pixels on each side, then by 60. All three tests have a 19-pixel horizontal span. The earliest frame after which the horizontal offset stays fixed changes from 190 to 188 to 185. Frame 192, one second before the end, sits inside the stable interval for all three patches.

The lowest correlation score is 0.894. That score describes visual similarity to the initial patch. Patch scale, deformation, highlights and a change in label design can bias the inferred position. A flat integer trace also leaves room for subpixel motion.
