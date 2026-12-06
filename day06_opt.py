import gc
import math
import sys
from collections import defaultdict


def solve(lines):
    graph = defaultdict(list)

    for line in lines:
        node, edges = line.split("-")
        neighbours = graph[node]
        edges = edges.split(",")
        for edge in edges:
            neighbours.append(edge)
            graph[edge].append(node)

    # OLD PART 1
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

    for node in graph:
        if len(graph[node]) == 2:
            corner = node
            break
    right, down = graph[corner]

    placed = {corner, right, down}
    first_row = [corner, right]
    first_col = [corner, down]

    for border in (first_row, first_col):
        while len(border) < n:
            for neighbour in graph[border[-1]]:
                if len(graph[neighbour]) < 4 and neighbour not in placed:
                    border.append(neighbour)
                    placed.add(neighbour)
                    break

    grid = [first_row]
    row_above = first_row
    for y in range(1, n):
        row = [first_col[y]]
        for above in row_above[1:]:
            for neighbour in graph[above]:
                if neighbour not in placed:
                    row.append(neighbour)
                    placed.add(neighbour)
                    break
        grid.append(row)
        row_above = row

    center_light = grid[n // 2][n // 2]

    def find(light):
        for y, row in enumerate(grid):
            if light in row:
                return (row.index(light), y)

    world_positions = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    target_light = "2026"

    def offset(origin, p):
        return (p[0] - origin[0], p[1] - origin[1])

    grid_origin = find("1")
    world_origin = world_positions["1"]

    grid_offset_2 = offset(grid_origin, find("2"))
    grid_offset_3 = offset(grid_origin, find("3"))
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

    dx, dy = transform(*offset(grid_origin, find(target_light)))
    x = world_origin[0] + dx
    y = world_origin[1] + dy
    target_position = f"{x},{y}"
    return center_light, target_position


if __name__ == "__main__":
    gc.disable()
    print("Go!", flush=True)

    lines = sys.stdin.read().split()
    part1, part2 = solve(lines)

    print(part1, part2)
