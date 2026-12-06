import re
import sys


def solve(lines):
    count_p1 = 0
    count_p2 = 0

    regex = re.compile(r"[?]*(?:([roygbv])(?:[?]|\1)*)?")

    for line in lines:
        for p in range(1, len(line) + 1):
            if all(regex.fullmatch(line[start::p]) for start in range(p)):
                count_p1 += p
                break
    barcode = "".join(lines)
    for p in range(1, len(barcode) + 1):
        if all(regex.fullmatch(barcode[start::p]) for start in range(p)):
            count_p2 = p
            break

    return count_p1, count_p2


if __name__ == "__main__":
    print("Go!", flush=True)

    lines = sys.stdin.read().strip().splitlines()
    count_p1, count_p2 = solve(lines)

    print(count_p1, count_p2)
