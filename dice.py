"""Roll dice: python dice.py 2d6"""
import random
import re
import sys


def roll(spec):
    match = re.fullmatch(r"([1-9]\d{0,2})d([1-9]\d{0,3})", spec)
    if not match:
        raise ValueError("use a form like 2d6")
    count, sides = map(int, match.groups())
    return [random.randint(1, sides) for _ in range(count)]


if __name__ == "__main__":
    try:
        rolls = roll(sys.argv[1] if len(sys.argv) > 1 else "1d6")
    except ValueError as error:
        sys.exit(str(error))
    print(rolls, "total", sum(rolls))
