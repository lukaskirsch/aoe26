import sys
from itertools import combinations


def solve(lines):
    count_p1 = 0
    count_p2 = 0

    positions = {
        (i, j) for i, line in enumerate(lines) for j, ch in enumerate(line) if ch == "#"
    }

    for (r1, c1), (r2, c2) in combinations(positions, 2):
        dr, dc = r2 - r1, c2 - c1
        for sr, sc in ((dc, -dr), (-dc, dr)):
            if (r1 + sr, c1 + sc) in positions and (r2 + sr, c2 + sc) in positions:
                if r1 == r2:
                    count_p1 += 1
                count_p2 += 1

    return count_p1 // 2, count_p2 // 4


if __name__ == "__main__":
    print("Go!", flush=True)

    lines = sys.stdin.read().strip().splitlines()

    print(*solve(lines))
