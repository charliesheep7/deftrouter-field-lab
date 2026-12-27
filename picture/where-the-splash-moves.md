# Can a splash carry the motion while the label stays relatively calm?

A product opening has two competing jobs. Water should move enough to catch attention, and the viewer should still be able to follow the can. In [Deftrouter’s opening shot](https://deftrouter.com/tools/product-photo-video-ad#opening), the upper splash band has a median high-motion value of **15.25 pixels per frame**, versus **1.42** in the central label band.

This test separates the two regions before reducing the shot to a single motion number.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Take frames 12 through 48, giving 36 adjacent pairs from 0.5 to 2 seconds. Estimate dense Farnebäck optical flow on half-size grayscale images. Multiply displacement by two to express it in original-image pixels.

For each pair, compute the 90th percentile of motion magnitude inside each hand-selected rectangle. Then take the median and maximum of those 36 values. The rectangles are indexed on the half-size image.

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

previous = None
speeds = []
for i, image in frames():
    if not 12 <= i <= 48:
        continue
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    small = cv.resize(gray, (360, 640), interpolation=cv.INTER_AREA)
    if previous is not None:
        flow = cv.calcOpticalFlowFarneback(previous, small, None,
                                          0.5, 3, 19, 3, 5, 1.2, 0)
        motion = np.linalg.norm(flow, axis=2) * 2
        top = motion[30:120, 55:305]
        center = motion[255:345, 105:255]
        speeds.append([np.percentile(top, 90), np.percentile(center, 90)])
    previous = small

for name, values in zip(["splash band", "label band"], np.asarray(speeds).T):
    print(f"{name} | median p90 {np.median(values):.2f} px/frame | "
          f"peak p90 {np.max(values):.2f}")
```

```text
splash band | median p90 15.25 px/frame | peak p90 29.46
label band | median p90 1.42 px/frame | peak p90 4.48
```

## What the difference suggests

The median high-motion statistic in the splash band is about eleven times the central band’s. The largest individual values deserve separate inspection because a single fast movement can cross the packaging.

The upper band’s 90th percentile exceeds the center’s in all 36 pairs. Replacing the 90th percentile with the median inside each region changes the two time medians to 7.95 and 1.29 pixels per frame. That gives about six times the movement. The direction of the difference holds while its magnitude depends on whether you focus on typical pixels or fast ones.

Specular water and low-texture surfaces challenge optical flow. The rectangles also include background and do not follow individual droplets or letters. Treat these figures as a way to prioritize review. For a different ad, redraw both regions and inspect the label at normal speed and frame by frame.
