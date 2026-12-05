# Episode 1: check_basket

`check_basket` adds up the best YES ask on every outcome of an event. Under $1 means a gap.

```bash
python check_basket.py
```

```text
{'cost': 0.98, 'gap': 0.02, 'arb': True}
{'cost': 1.01, 'gap': -0.01, 'arb': False}
```

**Try this:**

1. Nudge each price up or down by a cent or two.
2. Rerun it and watch the verdict flip.
3. Write down everything the function *assumes*. Keep that list. The series finds out what's on it, one episode at a time.
