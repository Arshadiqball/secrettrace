# secrettrace

A trace is kept only when it contains no secret marker.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `secretcanary` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_secrettrace.py
```
