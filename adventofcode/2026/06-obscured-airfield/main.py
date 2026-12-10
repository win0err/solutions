from collections import defaultdict, deque


def parse_input(filename):
    with open(filename) as file:
        graph = defaultdict(set)

        for line in file:
            a, bb = line.split('-')

            a = int(a)
            bb = list(int(i) for i in bb.split(','))

            graph[a].update(bb)

            for b in bb:
                graph[b].add(a)

        return graph


def solve_1(graph: dict[int, set[int]]):
    corners = set(k for k, v in graph.items() if len(v) == 2)
    candidates = set(graph.keys()) - corners

    dists_from_corner = {}

    for corner in corners:
        queue = deque([corner])
        dist = {corner: 0}

        while queue:
            node = queue.popleft()

            for neighbour in graph[node]:
                if neighbour not in dist:
                    dist[neighbour] = dist[node] + 1
                    queue.append(neighbour)

        dists_from_corner[corner] = dist


    for point in candidates:
        if len({dist[point] for dist in dists_from_corner.values()}) == 1:
            return point


def solve_2(graph: dict[int, set[int]]):
    pass


if __name__ == '__main__':
    graph = parse_input('input.txt')

    print(f'Task 1: {solve_1(graph)}')
    # print(f'Task 2: {solve_2(graph)}')
