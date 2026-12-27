# Which codec string should a web player test for this MP4?

The Deftrouter review file carries H.264 High Profile at level 3.1 with AAC Low Complexity audio. Its two codec identifiers are avc1.64001f and mp4a.40.2. The extension alone leaves out both details.

For a web player, extract the identifiers once from the actual export and store them with the asset manifest. This example checks the sample-entry prefixes, then inspects the AVC configuration and AAC object type in the decoder configuration bytes.

*Measured 2026-12-27 UTC · Python 3.12.6 and ffprobe 9.0.2*

Input file · [Deft-Muse2.mp4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4) · Save the original export beside the script.

```python
import json, subprocess

tracks = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-of", "json", "-show_entries",
    "stream=codec_type,codec_name,profile,level,codec_tag_string,mime_codec_string,extradata", "-show_data",
    "Deft-Muse2.mp4"
]))["streams"]
by_type = {s["codec_type"]: s for s in tracks}
assert len(tracks) == 2 and set(by_type) == {"video", "audio"}
ids = []
for kind in ("video", "audio"):
    s = by_type[kind]
    mime_id = s.get("mime_codec_string")
    assert mime_id, "Use a build of ffprobe with mime_codec_string support"
    assert mime_id.split(".")[0] == s["codec_tag_string"]
    hexline = s["extradata"].strip().splitlines()[0].split(": ",1)[1].split("  ",1)[0]
    config = bytes.fromhex(hexline)
    if kind == "video":
        assert config[0] == 1 and config[1:4].hex() == mime_id.split(".")[1]
        print("AVC profile, constraints, level",config[1:4].hex())
    else:
        object_type = config[0] >> 3
        assert object_type == int(mime_id.split(".")[-1]) == 2
        print("AAC audio object type",object_type)
    print(kind, s["codec_name"], s["profile"], mime_id)
    ids.append(mime_id)
print("AVC level", by_type["video"]["level"] / 10)
print('video/mp4; codecs="' + ", ".join(ids) + '"')
```

```text
AVC profile, constraints, level 64001f
video h264 High avc1.64001f
AAC audio object type 2
audio aac LC mp4a.40.2
AVC level 3.1
video/mp4; codecs="avc1.64001f, mp4a.40.2"
```

## Testing the selected browser

Pass the entire last line, including both codec identifiers, to a video element’s canPlayType method. An empty result is a reason to offer an alternate rendition or a download. For a nonempty result, play a short test on the actual target device and verify both picture and sound.

The byte checks here assume an AVC configuration record and a basic AAC audio object type. They do not validate the MP4 object type indication 40 or predict device-specific decode performance. Older ffprobe builds can omit mime_codec_string. The assertion points out that case so a missing field does not become a false compatibility verdict. Codec hints also leave out autoplay policy, device load and network conditions.

**Sources** · [Deftrouter product photo to video ad](https://deftrouter.com/tools/product-photo-video-ad) · [MDN on canPlayType](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType) · [Media type codec parameters](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/codecs_parameter) · [ffprobe](https://ffmpeg.org/ffprobe.html)
