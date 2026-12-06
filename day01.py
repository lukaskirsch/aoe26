import math
import sys
from collections import Counter


def solve(lines):
    result_p1 = 1
    result_p2 = 1
    ranked = Counter(map(int, lines)).most_common()

    result_p1 = math.prod(value for (value, _) in ranked[:3])
    result_p2 = math.prod(value for (value, _) in ranked[-3:])

    return result_p1, result_p2


if __name__ == "__main__":
    print("Go!", flush=True)

    lines = sys.stdin.read().strip().splitlines()
    result_p1, result_p2 = solve(lines)

    print(result_p1, result_p2)
