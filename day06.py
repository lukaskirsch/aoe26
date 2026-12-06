import math
import sys
from collections import defaultdict


def solve(lines):
    graph = defaultdict(set)

    for line in lines:
        node, edges = line.split("-")
        edges = edges.split(",")
        for edge in edges:
            graph[node].add(edge)
            graph[edge].add(node)

    # PART 1
    """ 
    peel = {k: set(v) for k, v in graph.items()}

    while len(peel) > 1:
        deletable = []
        for node, neighbours in peel.items():
            if len(neighbours) < 4:
                deletable.append(node)

        for node in deletable:
            edges = peel[node]
            del peel[node]
            for edge in edges:
                if edge in peel:
                    peel[edge].discard(node)
    center_light = next(iter(peel)) """

    n = math.isqrt(len(graph))
    pos = {}
    coord = {}

    def place(light, x, y):
        pos[(x, y)] = light
        coord[light] = (x, y)

    for node in graph:
        if len(graph[node]) == 2:
            corner = node
            break
    right, down = graph[corner]
    place(corner, 0, 0)
    place(right, 1, 0)
    place(down, 0, 1)

    for x in range(2, n):
        previous = pos[(x - 1, 0)]
        for neighbour in graph[previous]:
            if len(graph[neighbour]) < 4 and neighbour not in coord:
                place(neighbour, x, 0)
                break

    for y in range(2, n):
        previous = pos[(0, y - 1)]
        for neighbour in graph[previous]:
            if len(graph[neighbour]) < 4 and neighbour not in coord:
                place(neighbour, 0, y)
                break

    for y in range(1, n):
        for x in range(1, n):
            left = pos[(x - 1, y)]
            above = pos[(x, y - 1)]
            for neighbour in graph[left] & graph[above]:
                if neighbour not in coord:
                    place(neighbour, x, y)
                    break

    center_light = pos[(n // 2, n // 2)]

    world_positions = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    target_light = "2026"

    def offset(origin, p):
        return (p[0] - origin[0], p[1] - origin[1])

    grid_origin = coord["1"]
    world_origin = world_positions["1"]

    grid_offset_2 = offset(grid_origin, coord["2"])
    grid_offset_3 = offset(grid_origin, coord["3"])
    world_offset_2 = offset(world_origin, world_positions["2"])
    world_offset_3 = offset(world_origin, world_positions["3"])

    transforms = [
        lambda dx, dy: (dx, dy),
        lambda dx, dy: (-dx, dy),
        lambda dx, dy: (dx, -dy),
        lambda dx, dy: (-dx, -dy),
        lambda dx, dy: (dy, dx),
        lambda dx, dy: (-dy, dx),
        lambda dx, dy: (dy, -dx),
        lambda dx, dy: (-dy, -dx),
    ]

    for t in transforms:
        if t(*grid_offset_2) == world_offset_2 and t(*grid_offset_3) == world_offset_3:
            transform = t
            break

    dx, dy = transform(*offset(grid_origin, coord[target_light]))
    x = world_origin[0] + dx
    y = world_origin[1] + dy
    target_position = f"{x},{y}"
    return center_light, target_position


if __name__ == "__main__":
    print("Go!", flush=True)

    lines = sys.stdin.read().strip().splitlines()
    part1, part2 = solve(lines)

    print(part1, part2)
