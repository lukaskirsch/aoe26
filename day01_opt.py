import sys
from collections import Counter
from math import prod


def solve(data):
    ranked = Counter(data.split()).most_common()
    return (
        prod(int(value) for (value, _) in ranked[:3]),
        prod(int(value) for (value, _) in ranked[-3:]),
    )


if __name__ == "__main__":
    print("Go!", flush=True)
    print(*solve(sys.stdin.buffer.read()))
