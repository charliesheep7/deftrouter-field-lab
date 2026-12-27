# Does the orange palette survive the macro shot?

In the [Deftrouter ZEST ad](https://deftrouter.com/tools/product-photo-video-ad#example), saturated warm color covers a median **84.5%** of sampled pixels in the opening, **66.6%** in the detail and **90.5%** in the offer. A single average color for the whole clip would bury the dip.

This is a useful review when three shots need to feel like one campaign, especially if the detail includes reflective metal or water.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Use every fourth pixel in both dimensions. For OpenCV’s eight-bit HSV representation, the warm band wraps across red at hue 0. Count warm pixels only when saturation reaches 100 and value reaches 80. Separately count pixels with saturation below 60.

Assign frames to the [planned shot windows](https://deftrouter.com/tools/product-photo-video-ad/storyboard.csv) by their start time. The first two frames beginning at or after the planned boundaries are 63 and 135. Take the median of each frame’s coverage within each section.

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

samples = []
for i, frame in frames():
    # A four-pixel sampling grid keeps this test light.
    h, s, v = cv.split(cv.cvtColor(frame[::4, ::4], cv.COLOR_BGR2HSV))
    warm = (h <= 25) | (h >= 175)
    saturated = (s >= 100) & (v >= 80)
    samples.append([np.mean(warm & saturated), np.mean(s < 60)])

for label, a, b in [("opening", 0, 63), ("detail", 63, 135), ("offer", 135, 216)]:
    values = np.array(samples[a:b])
    print(f"{label} | warm {np.median(values[:,0]):.1%} | "
          f"muted {np.median(values[:,1]):.1%}")
```

```text
opening | warm 84.5% | muted 7.0%
detail | warm 66.6% | muted 11.7%
offer | warm 90.5% | muted 2.6%
```

## Interpreting the 17.9-point dip

The detail also contains a larger muted share. Before changing the grade, inspect which materials occupy more of the frame. The macro subject and the dark gradient behind the copy both affect the result.

Shot boundaries make a bigger difference than pixel sampling here. Using every pixel in the planned detail window gives a 66.56% median, close to 66.61% on the four-pixel grid. Keeping that grid but moving the detail window to frames 69–128, between the two histogram peaks, gives **59.80%**. Use the same boundaries for both versions when comparing a color grade.

These bands describe this particular palette. They do not measure a brand color against a calibrated reference. The warm and muted categories deliberately leave intermediate colors unclassified. For packaging approval, use an approved swatch and track the same material across shots.
