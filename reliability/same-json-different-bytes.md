# A JSON formatter changed the request after a disconnect

A Korean prompt came from a design brief. A second process loaded the stored JSON and re-serialized it with its own formatting defaults. Both processes see equal dictionaries, yet their outgoing bytes differ.

[Deftrouter’s video guide](https://deftrouter.com/help#create-video) requires the original request bytes for an allowed replay. This offline test separates semantic equality from wire equality and checks the other saved context as well. All labels are synthetic.

```python
import json
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Envelope:
    body: bytes
    credential_version: str
    history: bool
    request_label: str

payload = {"prompt": "  한 모금 🍊\r\n", "duration": 9, "model": "muse-video-2"}
original = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
stored = Envelope(original, "team-a-v3", True, "local-52")
rewritten = json.dumps(json.loads(original), sort_keys=True).encode()
assert json.loads(original) == json.loads(rewritten)
assert original != rewritten

def differences(a, b):
    fields = ("body", "credential_version", "history", "request_label")
    return [field for field in fields if getattr(a, field) != getattr(b, field)]

candidates = [
    replace(stored, body=rewritten),
    replace(stored, history=False, credential_version="team-a-v4"),
    replace(stored, body=bytes(original)),
]
result = [differences(stored, candidate) for candidate in candidates]
assert result == [["body"], ["credential_version", "history"], []]
assert json.loads(original)["prompt"] == payload["prompt"]
for row in result:
    print(", ".join(row) or "context matches")
```

```text
body
credential_version, history
context matches
```

Save the final encoded payload once. Preserve the prompt’s leading spaces, line endings, accents and emoji. A credential alias must resolve to the same key version even after rotation.

A match grants no permission to retry. A lost response still calls for checking Task Logs and Usage logs. This example never resends anything.
