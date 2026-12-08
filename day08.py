import math
import sys


def solve(seed, start, pw_len):
    missing = max(0, start + pw_len - 1 - len(seed))
    steps = (math.isqrt(8 * missing + 1) - 1) // 2
    if steps * (steps + 1) // 2 < missing:
        steps += 1

    pw_start = start - 1
    pw_end = start - 1 + pw_len

    prefix_len = max(len(seed), 2 * steps - 1)
    prefix = bytearray(prefix_len)
    prefix[:len(seed)] = seed.encode()
    block_start = len(seed)

    pw = bytearray(pw_len)

    for step in range(1, steps + 1):
        if block_start < prefix_len:
            fits = min(prefix_len - block_start, step)
            block = prefix[step - 1 : 2 * step - 1][::-1]
            prefix[block_start : block_start + fits] = block[:fits]

        if block_start < pw_end and block_start + step > pw_start:
            for idx in range(max(block_start, pw_start), min(block_start + step, pw_end)):
                offset = idx - block_start
                src_idx = (2 * step - 2) - offset
                pw[idx - pw_start] = prefix[src_idx]

        block_start += step

    return pw.decode()


if __name__ == "__main__":
    print("Go!", flush=True)

    lines = sys.stdin.read().strip().splitlines()
    seed = lines[0].split()[1]
    start = int(lines[1].split()[2])
    pw_len = int(lines[2].split()[2])

    result_p1 = solve(seed, start, pw_len)
    result_p2 = solve(seed, 10**14 + start, pw_len)

    print(result_p1, result_p2)
