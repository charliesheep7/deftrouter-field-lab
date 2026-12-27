# Nine frames to avoid when selecting a product thumbnail

The camera moves through an orange wipe between the condensation detail and the final product shot. Picking a thumbnail by a fixed timestamp can land inside that wipe. The [Deftrouter example](https://deftrouter.com/tools/product-photo-video-ad#example) has a particularly soft interval at **frames 125–133**, about 0.375 seconds.

A thumbnail picker can mark that interval for review before anyone spends time cropping the image.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Take the central patch spanning x = 120–599 and y = 400–859. This avoids most of the opening and closing typography. Halve the dimensions and measure the variance of its Laplacian, which responds to abrupt changes in neighboring pixel values. Inspect runs of at least four frames below a trial score of 20.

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

scores = []
for i, image in frames():
    crop = image[400:860, 120:600]
    gray = cv.cvtColor(crop, cv.COLOR_BGR2GRAY)
    thumb = cv.resize(gray, (240, 230), interpolation=cv.INTER_AREA)
    scores.append(cv.Laplacian(thumb, cv.CV_32F).var())

for i in (29, 84, 129, 190):
    print(f"frame {i} | variance {scores[i]:.1f}")
soft = np.flatnonzero(np.array(scores) < 20)
for run in np.split(soft, np.where(np.diff(soft) > 1)[0] + 1):
    if len(run) >= 4:
        print(f"inspect {run[0]}–{run[-1]} | {len(run)/24:.3f}s")
```

```text
frame 29 | variance 1053.6
frame 84 | variance 332.0
frame 129 | variance 2.4
frame 190 | variance 995.0
inspect 125–133 | 0.375s
```

## How to choose a replacement

Compare frame 129 with the intended detail frame 84. Their scores differ by more than two orders of magnitude. Start with frame 84 for a close-up or 190 for a product offer, then inspect the packaging at the intended display size.

Try replacing the cutoff of 20 with 10, then 30. All three settings flag the same nine frames, 125–133. At 24 fps, the interval starts at 5.208 seconds and ends just before 5.583 seconds. A picker taking a still at exactly 5.5 seconds would land on frame 132, inside that interval.

A smooth background can score low even when perfectly focused. Text, noise and high-frequency texture can score high while the product is unusable. Calibrate the crop and threshold again if the composition or sample size changes. The soft passage here is compatible with a deliberate transition.
