import sys

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
FURTHEST_FIRST = "rvbgyo"


def distance(program):
    current = 0
    count = 0
    for instruction in program:
        target = WAYPOINTS[instruction]
        diff = target - current
        count += (diff - 1) % 6 + 1
        current = target

    return count


def solve(program):
    return distance(program), distance(sorted(program, key=FURTHEST_FIRST.index))


if __name__ == "__main__":
    print("Go!", flush=True)
    program = sys.stdin.read().strip()
    print(*solve(program))
