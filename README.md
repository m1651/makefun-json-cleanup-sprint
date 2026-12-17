# JSON Cleanup Sprint

[![make.fun competition](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/m1651/makefun-json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/m1651/makefun-json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

An entry for the make.fun "JSON Cleanup Sprint: One Program, Perfect Output"
competition. `main.py` writes the entry text to `/output/entry.txt`: the source
code of a Node.js 22 program (standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id` in a single pass with
a `Map`, sorts the survivors by ascending numeric `id` (negatives and large
safe integers handled numerically), and writes the resulting JSON array to
stdout with every field preserved.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

The emitted Node.js program itself is run as:

```sh
echo '[{"id":2,"v":"b"},{"id":1,"v":"a"},{"id":2,"v":"dup"}]' | node entry.js
# [{"id":1,"v":"a"},{"id":2,"v":"b"}]
```
