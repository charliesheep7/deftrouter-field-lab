# Why accepting a video input can mislead an editor

Ten of the 17 video models list a video input. Only two of those ten explicitly advertise the edit task.

Your product has three buttons. “Use as motion reference” generates a fresh clip, “Replace the background” edits existing material and “Continue the action” extends a source. Matching everything on the presence of a video input routes some customers to the wrong task.

The first filter selected every video entry listing `video_url` as a reference type. Each value below is that model’s separate `supported_tasks` array. Compare the shortlist produced by a naive file picker with an explicit task lookup.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
tasks = {'google-gemini-omni-1.2-flash': ['generate', 'edit', 'extend'],
 'happywan-video': ['generate', 'extend'],
 'magi-2': ['generate'],
 'muse-video-2': ['generate', 'edit', 'extend'],
 'seedance-2.0': ['generate'],
 'seedance-2.0-fast': ['generate'],
 'seedance-2.0-mini': ['generate'],
 'seedance-2.5': ['generate', 'extend'],
 'wan-3.0': ['generate'],
 'wan-3.0-prime': ['generate']}
video_inputs = set(tasks)
can_edit = {model for model, modes in tasks.items() if 'edit' in modes}
can_extend = {model for model, modes in tasks.items() if 'extend' in modes}
print('Video input records', len(video_inputs))
print('Edit candidates', sorted(can_edit))
print('Extension without edit', sorted(can_extend - can_edit))
print('False positives for edit', len(video_inputs - can_edit))
assert 'magi-2' in video_inputs - can_edit
assert 'seedance-2.5' in can_extend - can_edit
assert 'muse-video-2' in can_edit & can_extend
```

```text
Video input records 10
Edit candidates ['google-gemini-omni-1.2-flash', 'muse-video-2']
Extension without edit ['happywan-video', 'seedance-2.5']
False positives for edit 8
```

## What to show in the interface

Keep the chosen verb in the project file. If the user changes models, show which verb would be lost before switching. An uploaded reference and an extension parent can require different identifiers even when the source footage is identical.

This audit checks the model-level task list. It cannot establish that an editor can perform a particular background replacement or accept the user’s clip. Check the model-specific source contract and request a new quote with the actual mode.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#muse-video-2)
