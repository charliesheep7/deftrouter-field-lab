# Can a batch worker resubmit a timed-out generation?

A client library might treat every HTTP 503 as a signal to repeat the last operation. For a paid video request that can start a second job. Put an evidence check between the network layer and any operator decision.

[Deftrouter’s retry guide](https://deftrouter.com/help#common-errors) describes two error flags. This offline table of synthetic responses tests missing information, contradictory outcomes and even a misleading string. The only permissive outcome routes to a person for review.

```python
def generation_decision(status, response):
    if status is None or status == 409:
        return "reconcile"
    if not isinstance(status, int) or not 400 <= status < 600:
        return "inspect response"
    if not isinstance(response, dict) or response.get("id"):
        return "reconcile"
    detail = response.get("error")
    if not isinstance(detail, dict):
        return "reconcile"
    if detail.get("submitted") is False and detail.get("retryable") is True:
        return "review permitted retry"
    return "reconcile"

clear = {"error": {"submitted": False, "retryable": True}}
examples = [
    (None, {}),
    (409, clear),
    (503, {"error": {"retryable": True}}),
    (503, {"error": {"submitted": False, "retryable": "true"}}),
    (503, {"id": "known-job", **clear}),
    (503, clear),
]
outcomes = [generation_decision(*case) for case in examples]
assert outcomes == ["reconcile"] * 5 + ["review permitted retry"]
assert generation_decision(200, {"status": "failed"}) == "inspect response"
for i, outcome in enumerate(outcomes, 1):
    print(i, outcome)
```

```text
1 reconcile
2 reconcile
3 reconcile
4 reconcile
5 reconcile
6 review permitted retry
```

The fourth example catches a Python trap. A nonempty string is truthy even if its value is `"false"`. Require real JSON booleans. The fifth catches an internally inconsistent fixture containing an ID.

Before any permitted retry, review the original request context and spending approval. Disable automatic generation retries in the SDK, reverse proxy and job worker separately.
