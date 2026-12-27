# What happens to the button lettering in a 180-pixel preview?

A button may remain visible after the text inside it fragments. In the [Deftrouter offer frame](https://deftrouter.com/tools/product-photo-video-ad#offer), the bright lettering forms seven connected regions at both 720 and 360 pixels of picture width. At 180 pixels, the chosen cutoff yields **15 regions** spanning six rows. A small change in the cutoff changes that count considerably.

The question is whether the words survive reduction, even when the surrounding dark shape still looks clear.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Use frame 190 and area-based resampling at four widths. A small central rectangle inside the button avoids the orange background. Mark pixels brighter than 180 in grayscale and count connected regions, allowing diagonal neighbors. Measure the vertical span between the first and last occupied rows.

All resizing happens in memory. No new video or artwork is saved.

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
        sample = image.copy()

for width in (720, 360, 180, 90):
    scale = width / 720
    small = cv.resize(sample, (width, int(1280 * scale)), interpolation=cv.INTER_AREA)
    gray = cv.cvtColor(small, cv.COLOR_BGR2GRAY)
    core = gray[round(287*scale):round(335*scale), round(276*scale):round(444*scale)]
    ink = (core > 180).astype(np.uint8)
    rows = np.flatnonzero(ink.any(axis=1))
    height = int(rows[-1] - rows[0] + 1) if rows.size else 0
    components = cv.connectedComponents(ink, connectivity=8)[0] - 1
    print(f"{width}px wide | text band {height}px | "
          f"bright pixels {ink.sum()} | islands {components}")
```

```text
720px wide | text band 32px | bright pixels 1434 | islands 7
360px wide | text band 16px | bright pixels 325 | islands 7
180px wide | text band 6px | bright pixels 66 | islands 15
90px wide | text band 1px | bright pixels 2 | islands 2
```

## A practical thumbnail decision

At 90 pixels wide, just two pixels clear the threshold. Use the larger preview to judge the button itself and consider a separate, simpler cover for very small placements. If the words must be readable in the small view, test a larger text treatment there.

Try brightness cutoffs of 150, 165, 180, 195 and 210. Both the 720- and 360-pixel views give seven regions at every cutoff. The 180-pixel view gives 6, 8, 15, 18 and 23. The useful warning is how dependent the smaller preview is on the threshold. A count of 15 alone is a poor test of whether anyone can read the button.

Connected regions are not letters. A counter can disappear, strokes can merge, and anti-aliased edges can drop below the threshold. The pixel widths refer to raster samples, not CSS widths or a device’s apparent size. Review the actual placement on the target screen.
