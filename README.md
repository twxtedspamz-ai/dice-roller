# dice-roller

Roll dice from the command line. Needs Python 3 and nothing else.

```
python dice.py            # one six-sided die
python dice.py d20        # one twenty-sided die
python dice.py 2d6+3      # two dice plus a bonus
python dice.py d20+5 2d8  # several rolls at once
```

Example output (your numbers will differ):

```
2d6+3: [4, 2] total 9
```

Limits: up to 999 dice with up to 9999 sides each.

## Tests

```
python -m unittest
```
