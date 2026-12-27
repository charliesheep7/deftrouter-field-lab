# Why accepting a video input can mislead an editor

Ten of the 17 video models list a video input. Only two of those ten explicitly advertise the edit task.

Your product has three buttons. “Use as motion reference” generates a fresh clip, “Replace the background” edits existing material and “Continue the action” extends a source. Matching everything on the presence of a video input routes some customers to the wrong task.

Each row keeps the public ID, whether the model lists `video_url` among its reference types, and the separate `supported_tasks` array. Starting with all 17 entries makes both filtering steps visible. Eight of the ten models a file picker might offer would fail the edit check.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
import json
import sys
from pathlib import Path

rows = [
    ('alibaba-happywan-prime', False, ['generate']),
    ('google-gemini-omni-1.2-flash', True, ['generate', 'edit', 'extend']),
    ('google-veo-3.1-lite', False, ['generate']),
    ('happywan-video', True, ['generate', 'extend']),
    ('kling-2.6', False, ['generate']),
    ('kling-4.5-preview', False, ['generate']),
    ('kling-o1', False, ['generate']),
    ('magi-2', True, ['generate']),
    ('muse-video-2', True, ['generate', 'edit', 'extend']),
    ('pixverse-7', False, ['generate']),
    ('seedance-1-0-pro-fast', False, ['generate']),
    ('seedance-2.0', True, ['generate']),
    ('seedance-2.0-fast', True, ['generate']),
    ('seedance-2.0-mini', True, ['generate']),
    ('seedance-2.5', True, ['generate', 'extend']),
    ('wan-3.0', True, ['generate']),
    ('wan-3.0-prime', True, ['generate']),
]
if len(sys.argv) == 3 and sys.argv[1] == '--catalog':
    data = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))['data']
    rows = [(r['id'], 'video_url' in r['reference_types'], r['supported_tasks'])
            for r in data]

if len({row[0] for row in rows}) != len(rows):
    raise ValueError('Duplicate model ID in the catalog')
tasks = {name: modes for name, accepts, modes in rows if accepts}
print('All video models', len(rows))
video_inputs = set(tasks)
can_edit = {model for model, modes in tasks.items() if 'edit' in modes}
can_extend = {model for model, modes in tasks.items() if 'extend' in modes}
print('Video input records', len(video_inputs))
print('Edit candidates', sorted(can_edit))
print('Extension without edit', sorted(can_extend - can_edit))
print('False positives for edit', len(video_inputs - can_edit))
assert can_edit | can_extend <= video_inputs
```

```text
All video models 17
Video input records 10
Edit candidates ['google-gemini-omni-1.2-flash', 'muse-video-2']
Extension without edit ['happywan-video', 'seedance-2.5']
False positives for edit 8
```

## Check your picker against a fresh catalog

Save the [public capability feed](https://api.deftrouter.com/v1/videos/models) as `models.json` and the code above as `verbs.py`. Run `python3 verbs.py --catalog models.json`. Compare the two sets of IDs with your current edit and extend menus. A changed count alone cannot tell you which product controls to adjust.

## What to show in the interface

Keep the chosen verb in the project file. If the user changes models, show which verb would be lost before switching. An uploaded reference and an extension parent can require different identifiers even when the source footage is identical.

This audit checks the model-level task list. It cannot establish that an editor can perform a particular background replacement or accept the user’s clip. Check the model-specific source contract and request a new quote with the actual mode.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#muse-video-2)
