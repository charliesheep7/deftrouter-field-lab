# Turn a failed status check into a shareable support note

A debug capture contains a customer prompt, a credential field and a private download address. Pasting the whole capture into a support ticket would disclose more than the investigator needs.

[Deftrouter’s support guide](https://deftrouter.com/help#contact) identifies useful correlation fields. Build a fresh record from those fields. This offline example uses synthetic data, rejects naive timestamps and accepts only a restricted local request-ID format. It makes no network requests.

```python
from datetime import datetime, timezone
import re

def note(event):
    stamp = datetime.fromisoformat(event["at"])
    if stamp.utcoffset() is None:
        raise ValueError("supply a timezone")
    code = event["status"]
    if type(code) is not int or not 100 <= code <= 599:
        raise ValueError("invalid HTTP status")
    result = {"at_utc": stamp.astimezone(timezone.utc).isoformat(), "http": code}
    headers = {k.lower(): v for k, v in event.get("headers", {}).items()}
    rid = headers.get("x-request-id") or event.get("request_id")
    if isinstance(rid, str) and re.fullmatch(r"[A-Za-z0-9._-]{1,96}", rid):
        result["request_id"] = rid
    return result

sample = {
    "at": "2026-04-02T00:15:00+09:00",
    "status": 503,
    "headers": {"X-Request-ID": "demo-447", "Authorization": "omitted"},
    "prompt": "private draft",
    "download_address": "private address",
}
card = note(sample)
assert set(card) == {"at_utc", "http", "request_id"}
assert card["at_utc"].startswith("2026-04-01T15:15")
assert "request_id" not in note({**sample, "headers": {"x-request-id": "a\nb"}})
for field, value in card.items():
    print(field, value)
```

```text
at_utc 2026-04-01T15:15:00+00:00
http 503
request_id demo-447
```

The timestamp crosses a calendar day when converted from Seoul time to UTC. Preserve the offset or normalize explicitly. A date without a timezone can send a search to the wrong shift.

Review the request identifier before sending the note privately. A character filter cannot establish that a field contains safe data. Keep the video task ID separately for polling. Neither identifier authenticates an API call.
