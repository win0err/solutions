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

    squares = 0

    for a, b in combinations(sorted(points), 2):
        ax, ay = a
        bx, by = b

        # vector
        vx, vy = bx - ax, by - ay

        # 90 deg: (x,y) -> (−y,x), rotated vector
        vrx, vry = -vy, vx

        c = ax + vrx, ay + vry
        d = bx + vrx, by + vry

        if c in points and d in points:
            squares += 1

    # each square is counted twice: once from each side at a shared corner
    return squares // 2


if __name__ == '__main__':
    field = parse_input('input.txt')

    print(f'Task 1: {solve_1(field)}')
    print(f'Task 2: {solve_2(field)}')
