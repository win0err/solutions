from itertools import pairwise


WAYPOINTS = 'roygbv'
LOOP = len(WAYPOINTS)

DISTANCES = {
    (start, end): (WAYPOINTS.index(end) - WAYPOINTS.index(start)) % LOOP or LOOP
    for start in WAYPOINTS
    for end in WAYPOINTS
}


def parse_input(filename):
    with open(filename) as file:
        return file.readline().strip()


def solve_1(prog: str):
    route = WAYPOINTS[0] + prog

    return sum(DISTANCES[pair] for pair in pairwise(route))


def solve_2(prog: str):
    cycle = WAYPOINTS[1:] + WAYPOINTS[0]
    best_path = [ch for ch in reversed(cycle) if ch in set(prog)]

    connections = list(pairwise(best_path))
    connections_length = sum(DISTANCES[pair] for pair in pairwise(best_path))

    repeats = len(prog) - len(connections)

    return connections_length + repeats * LOOP


if __name__ == '__main__':
    prog = parse_input('input.txt')

    print(f'Task 1: {solve_1(prog)}')
    print(f'Task 2: {solve_2(prog)}')
