"""Roll dice: python dice.py 2d6+3"""
import random
import re
import sys


def roll(spec):
    """Return (rolls, total) for a spec like 2d6, d20 or 4d8-1."""
    match = re.fullmatch(r"([1-9]\d{0,2})?d([1-9]\d{0,3})([+-]\d{1,4})?", spec.lower())
    if not match:
        raise ValueError("use a form like 2d6, d20 or 4d8-1")
    count, sides, bonus = match.groups()
    rolls = [random.randint(1, int(sides)) for _ in range(int(count or 1))]
    return rolls, sum(rolls) + int(bonus or 0)


if __name__ == "__main__":
    try:
        for spec in sys.argv[1:] or ["1d6"]:
            rolls, total = roll(spec)
            print(f"{spec}: {rolls} total {total}")
    except ValueError as error:
        sys.exit(str(error))
