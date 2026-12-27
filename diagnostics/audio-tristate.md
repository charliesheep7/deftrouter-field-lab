# A toggle, a default and an audio upload answer three different questions

PixVerse 7 lists an audio reference but no audio toggle. Both Muse 2 and Seedance 2.5 list a toggle, with opposite output defaults.

A museum kiosk has to play silently. A campaign team also wants to upload an approved sound cue as a reference. A single “supports audio” badge cannot safely express both requirements.

Sample six Deftrouter video records. Preserve the explicit `audio_toggle` result, the `audio_default` if supplied and the membership of `audio_url` in the reference list. Preserve missing booleans as None. An absent default should lead the producer to check the contract before they rely on it.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
# model -> (toggle advertised, default audio, audio input listed)
records = {'muse-video-2': (True, True, True),
 'seedance-2.5': (True, False, True),
 'happywan-video': (True, True, True),
 'pixverse-7': (False, None, True),
 'kling-2.6': (None, None, False),
 'wan-3.0': (True, None, True)}
def advise(toggle, default, accepts):
    silence = 'request false' if toggle is True else 'check output policy'
    cue = 'cue field listed' if accepts else 'no cue field listed'
    return silence, cue, {True:'on', False:'off', None:'unspecified'}[default]
for name, flags in records.items():
    print(name, ' | '.join(advise(*flags)))
assert advise(*records['wan-3.0'])[2] == 'unspecified'
assert advise(*records['pixverse-7'])[:2] == ('check output policy', 'cue field listed')
```

```text
muse-video-2 request false | cue field listed | on
seedance-2.5 request false | cue field listed | off
happywan-video request false | cue field listed | on
pixverse-7 check output policy | cue field listed | unspecified
kling-2.6 check output policy | no cue field listed | unspecified
wan-3.0 request false | cue field listed | unspecified
```

## Delivering a silent master

Check the task-specific combinations before setting `generate_audio`. A model that accepts a sound file can still restrict how it is used. A model without a toggle may produce silent output, fixed audio, or another documented behavior.

For the kiosk master, verify the exported file’s streams locally and remove any audio track during finishing if the venue requires it. For the ad, keep the approved sound file on a separate timeline. Confirm the price for the exact media combination before authorizing generation.

**Sources** · [Deftrouter video capabilities](https://api.deftrouter.com/v1/videos/models) · [Deftrouter guide](https://deftrouter.com/help#happywan-video)
