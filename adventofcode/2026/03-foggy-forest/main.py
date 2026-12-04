from itertools import combinations

type Field = dict[int, set[int]]


def parse_input(filename):
    with open(filename) as file:
        field: Field = {}

        for y, line in enumerate(file):
            field[y] = {i for i, ch in enumerate(line) if ch == '#'}

        return field


def solve_1(field: Field):
    prepared = { y: list(combinations(sorted(cols), 2)) for y, cols in field.items() }
    squares = 0

    for y, pairs in prepared.items():
        for pair in pairs:
            size = pair[1] - pair[0]

            if y + size in prepared and pair in prepared[y + size]:
                squares += 1

    return squares


def solve_2(field: Field):
    points = {(x, y) for y, cols in field.items() for x in cols}

    squares = set()

    for a, b in combinations(sorted(points), 2):
        ax, ay = a
        bx, by = b

        vec = bx - ax, by - ay
        xv, yv = vec

        # 90 deg: (x,y) -> (−y,x), −90 deg: (x,y) -> (y,−x)
        for v in (-yv, xv), (yv, -xv):
            c = ax + v[0], ay + v[1]
            d = bx + v[0], by + v[1]

            if c in points and d in points:
                squares.add(tuple(sorted((a, b, c, d))))

    return len(squares)


if __name__ == '__main__':
    field = parse_input('input.txt')

    print(f'Task 1: {solve_1(field)}')
    print(f'Task 2: {solve_2(field)}')
