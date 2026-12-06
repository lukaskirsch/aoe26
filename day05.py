import itertools
import re
import sys


def append_digit(x: int, arg) -> int:
    return int(str(x) + arg)


def mult(x: int, arg) -> int:
    return x * int(arg)


def divide(x: int, arg) -> int:
    return x // int(arg)


def replace(x: int, arg) -> int:
    return int(str(x).replace(arg[0], arg[1]))


def to_oct(x: int, arg) -> int:
    return int(oct(x)[2:])


def bksp(x: int, arg) -> int:
    return x // 10


def parse(token: str):
    if token.isdigit():
        return (append_digit, token)
    elif token.startswith("*"):
        return (mult, token[1:])
    elif token.startswith("/"):
        return (divide, token[1:])
    elif re.fullmatch(r"(\d+)->(\d+)", token):
        tokens = token.split("->")
        return (replace, tokens)
    elif token == "oct":
        return (to_oct, None)
    elif token == "bksp":
        return (bksp, None)
    else:
        raise ValueError(token)


def solve(tokens):
    count_p1 = 0
    count_p2 = 0

    buttons = [parse(t) for t in tokens]
    s = set()
    for k in range(4):
        for sequence in itertools.product(buttons, repeat=k):
            x = 0
            for func, arg in sequence:
                x = func(x, arg)
            s.add(x)

    count_p1 = sum(s)

    todo = [0]
    seen = {0}

    for value in todo:
        for func, arg in buttons:
            y = func(value, arg)
            if y > 9999:
                y = value
            if y not in seen:
                todo.append(y)
                seen.add(y)
    count_p2 = sum(seen)
    return count_p1, count_p2


if __name__ == "__main__":
    print("Go!", flush=True)

    line = sys.stdin.read().strip()
    tokens = re.findall(r"\[(.*?)\]", line)
    count_p1, count_p2 = solve(tokens)

    print(count_p1, count_p2)
