# A centered 4:5 crop keeps the button and loses most of the headline

The [closing shot in Deftrouter’s ad](https://deftrouter.com/tools/product-photo-video-ad#offer) places a credit, a product title and a dark button above a can. At frame 190, a centered 4:5 crop keeps **100% of the dark button pixels and only 11.4% of the dark title pixels**. A thumbnail can look actionable while leaving the product name unreadable.

Use this test before approving a batch of automatic reframes.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Frame 190 begins at 7.917 seconds. Three hand-selected horizontal strips isolate the credit, title and button on an orange background. Grayscale values below 90 approximate dark ink in those strips. For each crop, divide retained dark pixels by the original dark-pixel count in the same strip.

The dimensions are calculated on the 720 × 1280 source. The test only creates Boolean masks in memory.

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

for i, image in frames():
    if i == 190:
        gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

mask = gray < 90
zones = {"credit": (30, 110), "title": (120, 230), "button": (250, 370)}
for name, height, top in [("4:5", 900, 190), ("square", 720, 280),
                          ("4:5 shifted", 900, 24)]:
    kept = np.zeros_like(mask)
    kept[top:top + height] = True
    coverage = []
    for zone, (a, b) in zones.items():
        ink = mask[a:b]
        assert ink.any()
        coverage.append(f"{zone} {np.sum(ink & kept[a:b]) / ink.sum():.1%}")
    print(name, "|", " | ".join(coverage))
```

```text
4:5 | credit 0.0% | title 11.4% | button 100.0%
square | credit 0.0% | title 0.0% | button 89.1%
4:5 shifted | credit 100.0% | title 100.0% | button 100.0%
```

## Which crop should ship?

The shifted 4:5 crop starts at row 24 and saves the full upper text stack. It also ends at row 923, cutting into the can. Use it as a diagnostic comparison. A finished 4:5 layout may need a smaller product and a recomposed headline.

Check how much the brightness cutoff matters before moving the headline. On frame 190, cutoffs of 70, 90 and 110 leave 11.29%, 11.35% and 11.47% of the title mask in the centered crop. All three discard roughly eight out of nine dark pixels. The [interactive crop inspector](https://huggingface.co/spaces/SihanCh/Deftrouter-Crop-Inspector) lets you compare offsets across the full offer.

The button metric mostly tracks its plum fill. It cannot establish whether the light lettering is readable. Likewise, preserving 11.4% of title ink says nothing about how many characters survived. Always inspect the full edit after moving the copy.
