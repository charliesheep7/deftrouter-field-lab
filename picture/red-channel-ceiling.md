# Are the orange highlights actually blowing out to white?

A red-channel warning flashes over a tangerine product shot. At the strongest warning in the [Deftrouter example](https://deftrouter.com/tools/product-photo-video-ad#example), **6.643%** of the frame’s red samples are near the ceiling. The share of pixels near the ceiling in all three channels rounds to **0.000%**.

Before pulling down overall exposure, separate a hot color channel from a neutral highlight.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Treat a value of 250 or higher as near the eight-bit ceiling. Run three masks over every pixel, then examine the frame with the largest red-channel share. The third mask asks how much of that area also has both green and blue below 210.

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
for i, image in frames():
    b, g, r = cv.split(image)
    samples.append([np.mean(r >= 250),
                    np.mean((r >= 250) & (g >= 250) & (b >= 250)),
                    np.mean((r >= 250) & (g < 210) & (b < 210))])
data = np.asarray(samples)
peak = int(data[:, 0].argmax())
print("peak frame", peak)
for name, series in zip(["red", "all channels", "red with low green and blue"], data.T):
    print(f"{name} | median {np.median(series):.3%} | at peak {series[peak]:.3%}")
```

```text
peak frame 68
red | median 1.721% | at peak 6.643%
all channels | median 0.011% | at peak 0.000%
red with low green and blue | median 0.296% | at peak 0.009%
```

## Read the three masks together

Frame 68 occurs in the transition into the macro view. Almost none of its high-red pixels also have both other channels below 210. Inspect bright yellow-orange material and reflections before assuming that deep red packaging is the only issue.

Near-ceiling samples can still retain useful variation. A rounded value of 0.000% can conceal a few pixels. This test works on decoded display values, so it cannot recover scene exposure or prove what happened upstream. Use a reference still to assess the actual loss of surface detail.
