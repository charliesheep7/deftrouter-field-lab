# How many matched image and video pairs fit a shared wallet?

In the first example a key limit caps the run at 12 pairs. In the second, protecting funds for another team cuts capacity to eight.

A coordinator wants to start a batch without consuming funds set aside for a second team. An image and its follow-on clip form a pair. Quoting each item against the full balance independently can authorize more work than the pair budget permits.

Use one 2K Muse Image output and one six-second Muse 2 clip at 720p per pair, without paid references. The examples use hypothetical balances and limits in Credits. The example uses the public conversion of 10 Credits per USD.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
image = D('0.0085')
video = 6 * D('0.016')
pair = (image + video) * 10

def capacity(wallet, key_remaining, protected):
    if wallet is None or key_remaining is None:
        return 'check balance visibility'
    usable = min(max(wallet - protected, 0), key_remaining)
    return int(usable // pair)

print('Credits per pair', pair)
print('Key binding', capacity(D('35'), D('13'), D('8')))
print('Wallet reserve binding', capacity(D('17'), D('13'), D('8')))
print('Unknown wallet', capacity(None, D('13'), D('8')))
assert capacity(D('35'), D('13'), D('8')) == 12
assert capacity(D('17'), D('13'), D('8')) == 8
```

```text
Credits per pair 1.0450
Key binding 12
Wallet reserve binding 8
Unknown wallet check balance visibility
```

## Why a pair matters

Keep the uncommitted video portion reserved in the project plan after the still is approved. If separate teams consume the same wallet, record each approval in one place and refresh available funds before the next order. The protected amount is a team preference. This example reserves no actual Credits.

Treat a missing balance as unknown. A key owner may need to confirm its allowance independently. Refresh the image rate and obtain each exact video quote. Using fresh values is especially important when another job already has a hold.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#video-budget)
