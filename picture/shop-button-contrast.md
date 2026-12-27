# How quickly does the Shop now button become distinct?

The [Deftrouter end card](https://deftrouter.com/tools/product-photo-video-ad#offer) fades in above the can. At 6.458 seconds, a local brightness ratio inside the button measures **2.9**. At 6.750 seconds it reaches **15.4**. Measuring only the last frame would conceal the transition.

The goal is to select representative frames for a legibility review. This calculation gives an estimate of the button’s visual separation from its lettering.

## Reproduce the measurement

Save the [original Deftrouter example MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) as `Deft-Muse2.mp4` in your working directory. The figures below use Python 3.12, OpenCV 5.0.0 and NumPy 2.2.6. Frame numbers start at zero.

Assume an sRGB-like display curve and estimate relative luminance after reversing OpenCV’s BGR channel order. Sample a central region containing letters and a side region inside the dark fill. The 95th percentile of the first region approximates bright letter interiors. The median of the second approximates the fill.

The sample rectangles stay fixed while the button moves into position, so the earliest reading includes the cost of that motion.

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

def luminance(bgr):
    rgb = bgr[..., ::-1].astype(np.float64) / 255
    linear = np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)
    return linear @ np.array([.2126, .7152, .0722])

hold = []
for i, image in frames():
    if i < 155:
        continue
    inner = luminance(image[286:337, 275:445])
    side = luminance(image[297:326, 250:275])
    light = np.percentile(inner, 95)
    dark = np.median(side)
    if i >= 162:
        hold.append((light+.05)/(dark+.05))
    if i not in [155, 159, 162, 190, 215]:
        continue
    print(f"{i} | {i/24:.3f}s | light {light:.3f} | fill {dark:.3f} | "
          f"ratio {(light+.05)/(dark+.05):.1f}")
print(f"last {len(hold)} frames | min {min(hold):.2f} | max {max(hold):.2f}")
```

```text
155 | 6.458s | light 0.424 | fill 0.115 | ratio 2.9
159 | 6.625s | light 0.869 | fill 0.014 | ratio 14.3
162 | 6.750s | light 0.917 | fill 0.013 | ratio 15.4
190 | 7.917s | light 0.925 | fill 0.013 | ratio 15.6
215 | 8.958s | light 0.922 | fill 0.013 | ratio 15.5
last 54 frames | min 15.45 | max 15.58
```

## How to review the fade

Compare the first, third and last rows at phone size. Across all 54 full-opacity frames the local ratio ranges from 15.45 to 15.58. Framing a review around the final second alone would miss the much larger change during the fade. If a shorter edit ends during the fade, consider bringing the button in earlier.

This is a sampled pixel ratio from video with an assumed transfer curve. It cannot certify accessibility, measure text recognition or predict clicks. Different color conversions and display pipelines can move the values. Inspect letter edges and apparent size separately.
