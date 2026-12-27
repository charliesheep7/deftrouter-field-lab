# A product label must land on the approved end card. Which 720p requests can take both frames?

Seven of nine models that list a 720p tier also list both frame roles. PixVerse 7 advertises only the first and Veo 3.1 Lite advertises neither.

For a beverage reveal, the designer sends two stills. The first establishes the color palette, the second defines the label position at the end. A gallery that accepts two pictures may treat them as unordered references. That breaks the creative contract.

The table pairs every model with an explicit 720p tier with its `supported_frame_images` list. Require named roles for both ends. Keep the one-image options visible to the designer, but label the missing control.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
roles = {'google-gemini-omni-1.2-flash': ['first_frame', 'last_frame'],
 'google-veo-3.1-lite': [],
 'happywan-video': ['first_frame', 'last_frame'],
 'muse-video-2': ['first_frame', 'last_frame'],
 'pixverse-7': ['first_frame'],
 'seedance-2.0': ['first_frame', 'last_frame'],
 'seedance-2.0-fast': ['first_frame', 'last_frame'],
 'seedance-2.0-mini': ['first_frame', 'last_frame'],
 'seedance-2.5': ['first_frame', 'last_frame']}
required = {'first_frame', 'last_frame'}
for name, supported in roles.items():
    missing = required.difference(supported)
    print(name, ', '.join(sorted(missing))+' missing' if missing else 'candidate')

two = [name for name, supported in roles.items() if required.issubset(supported)]
assert 'muse-video-2' in two and 'pixverse-7' not in two
assert len(two) == 7
```

```text
google-gemini-omni-1.2-flash candidate
google-veo-3.1-lite first_frame, last_frame missing
happywan-video candidate
muse-video-2 candidate
pixverse-7 last_frame missing
seedance-2.0 candidate
seedance-2.0-fast candidate
seedance-2.0-mini candidate
seedance-2.5 candidate
```

## How to protect the packshot

Give the compositor a separate copy of the original final still. Even a valid pair of controls cannot guarantee type fidelity. Compare the last frame against the artwork at full size and hold the approved still in the edit if the model changes a character.

On the [Deftrouter ad example](https://deftrouter.com/tools/product-photo-video-ad#sample-evidence), distinguish two stills used to guide the shot from the text layer applied afterward. For a new order, verify the selected task permits both roles together, then quote the request.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#muse-video-2)
