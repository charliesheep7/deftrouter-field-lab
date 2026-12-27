# Choose an output budget that leaves room for a video run

In this scenario, 866 output tokens per request keep the modeled total below the three-dollar planning allowance. The next token per request takes the batch over budget.

A creative pipeline sends 50 independent planning requests and reserves $2 of a hypothetical $5 internal budget for video. Each GPT-6.3 Astra request uses an estimated 4,000 uncached input tokens. How many output tokens per request fit the planning allowance?

Compute a conservative integer ceiling under this budget model. Round down after allocating the input cost to every request. The result is specific to the project budget.

*Offline example · Python 3.9+ · Deftrouter public snapshot from 2026-12-27 UTC*

```python
from decimal import Decimal as D
count, inputs = 50, 4000
input_rate, output_rate = D('7.2'), D('36')
allowance = D('5') - D('2')
def batch(outputs):
    return count * (inputs*input_rate + outputs*output_rate) / 1_000_000
if batch(0) > allowance:
    raise ValueError('Revise the number of requests before allocating output')
limit = int((allowance - batch(0)) * 1_000_000 // (count * output_rate))
print('Per request output allowance', limit)
print('Estimated maximum USD', batch(limit))
print('First step over USD', batch(limit + 1))
assert batch(limit) <= allowance < batch(limit + 1)
```

```text
Per request output allowance 866
Estimated maximum USD 2.9988
First step over USD 3.0006
```

## Check the deliverable before setting a cap

Use the result to decide whether a complete shot list fits. If it does not, reduce the number of briefs or revisit the reserve with the project owner. Setting a tight completion allowance can cut off a structured response mid-field.

The example uses ordinary token rates and assumes every request reaches its cap. Wallet holds, attachments, concurrent keys and different input counts can require more headroom. Check current prices and output options before submitting work. Obtain a separate video quote to replace the hypothetical reserve.

**Sources** · [Deftrouter price feed](https://api.deftrouter.com/v1/pricing) · [Deftrouter guide](https://deftrouter.com/help#chat-limits)
