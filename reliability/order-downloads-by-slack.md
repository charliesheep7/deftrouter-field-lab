# Three clips are ready and the archive worker has one transfer slot

The smallest video arrived first. A larger file will lose its direct download window sooner. A simple FIFO worker may spend its first few minutes on the wrong clip.

[Deftrouter’s download window](https://deftrouter.com/help#download) makes completion times operationally useful. This offline planner assumes all three tasks are already completed, their remaining windows are known and the worker serves one transfer at a time. File sizes and throughput are synthetic.

```python
from math import ceil

# Local label, remaining MiB, seconds until conservative deadline.
clips = [("thumbnail-test", 32, 130), ("final", 240, 65), ("localized", 128, 110)]

def schedule(rows, rate):
    elapsed = 0
    result = []
    for name, size, deadline in rows:
        elapsed += 2 + ceil(size / rate)
        result.append((name, elapsed, deadline - elapsed))
    return result

ordered = sorted(clips, key=lambda row: row[2])
fifo = schedule(clips, 4)
urgent = schedule(ordered, 4)
assert fifo[1][2] == -7
assert all(slack > 0 for _, _, slack in urgent)
minimum = next(rate for rate in range(1, 101)
               if min(row[2] for row in schedule(ordered, rate)) > 0)
assert minimum == 4
for name, finish, spare in urgent:
    print(name, "finish", finish, "spare", spare)
print("minimum whole MiB/s", minimum)
```

```text
final finish 62 spare 3
localized finish 96 spare 14
thumbnail-test finish 106 spare 24
minimum whole MiB/s 4
```

The first clip in the revised plan still has just three seconds to spare. At four MiB per second, even a small dip in throughput could consume that margin. Reserve extra time for retries before trusting a schedule.

Earliest deadline first works well for this fixed queue. Recompute after each completion or arrival. If even the revised schedule misses a deadline, flag the specific clip for immediate attention and check whether an unexpired saved copy exists.
