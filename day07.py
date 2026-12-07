import sys
from fractions import Fraction


def parse(line):
    words = line.split()
    name = words[0]
    if len(words) == 4:
        x, y = map(int, words[3].split(","))
        return name, ("at", x, y)
    elif len(words) == 5:
        dx, dy = map(int, words[2].split(","))
        anchor = words[4]
        return name, ("from", dx, dy, anchor)
    elif len(words) == 6:
        first = words[3]
        second = words[5]
        return name, ("between", first, second)
    else:
        raise ValueError(line)


def equations(lines, axis):
    eqs = []
    for line in lines:
        name, rule = parse(line)
        match rule:
            case ("at", x, y):
                eqs.append(({name: 1}, (x, y)[axis]))
            case ("from", dx, dy, anchor):
                eqs.append(({name: 1, anchor: -1}, (dx, dy)[axis]))
            case ("between", first, second):
                eqs.append(({name: 2, first: -1, second: -1}, 0))
    return eqs


def subtract(eq, pivot_eq, factor):
    coeffs, rhs = eq
    pivot_coeffs, pivot_rhs = pivot_eq
    new_coeffs = dict(coeffs)
    for name, value in pivot_coeffs.items():
        new_coeffs[name] = coeffs.get(name, 0) - (factor * value)

        if new_coeffs[name] == 0:
            del new_coeffs[name]
    new_rhs = rhs - (factor * pivot_rhs)
    return new_coeffs, new_rhs


def reduce(eq, pivots):
    while True:
        names = [name for name in eq[0] if name in pivots]
        if not names:
            return eq
        name = names[0]
        eq = subtract(eq, pivots[name], eq[0][name])


def normalize(eq, name):
    coeffs, rhs = eq
    factor = coeffs[name]
    new_coeffs = {}
    for n, value in coeffs.items():

        new_coeffs[n] = Fraction(value, factor)
    new_rhs = Fraction(rhs, factor)
    return new_coeffs, new_rhs


def gauss(eqs):
    pivots = {}
    for eq in eqs:
        eq = reduce(eq, pivots)
        if not eq[0]:
            continue
        name = next(iter(eq[0]))
        pivot = normalize(eq, name)
        for other, other_eq in pivots.items():
            if name in other_eq[0]:
                pivots[other] = subtract(other_eq, pivot, other_eq[0][name])
        pivots[name] = pivot
    return pivots


def solve(lines):
    rules = {}
    for line in lines:
        name, rule = parse(line)
        rules[name] = rule

    def position(name):
        match rules[name]:
            case ("at", x, y):
                return x, y
            case ("from", dx, dy, anchor):
                anchor_x, anchor_y = position(anchor)
                return anchor_x + dx, anchor_y + dy
            case ("between", first, second):
                first_x, first_y = position(first)
                second_x, second_y = position(second)
                return (first_x + second_x) // 2, (first_y + second_y) // 2

    x, y = position("SHOVEL")

    eqs_x = equations(lines, 0)
    eqs_y = equations(lines, 1)

    pivots_x = gauss(eqs_x)
    pivots_y = gauss(eqs_y)

    return f"{x},{y}", f"{int(pivots_x["X"][1])},{int(pivots_y["X"][1])}"


if __name__ == "__main__":
    print("Go!", flush=True)

    lines = sys.stdin.read().strip().splitlines()
    part1, part2 = solve(lines)

    print(part1, part2)
