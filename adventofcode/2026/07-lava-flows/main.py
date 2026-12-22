def parse_input(filename) -> dict[str, tuple]:
    with open(filename) as file:
        text = file.read()

    entries = {}

    for line in text.splitlines():
        tokens = line.split()

        match tokens:
            case [name, 'is', 'at', xy]:
                x, y = map(int, xy.split(','))
                entries[name] = ('coords', (x, y))

            case [name, 'is', xy, 'from', base]:
                dx, dy = map(int, xy.split(','))
                entries[name] = ('from', (base, dx, dy))

            case [name, 'is', 'between', a, 'and', b]:
                entries[name] = ('between', (a, b))

    return entries


def coords(name: str, entries: dict[str, tuple]) -> tuple[int, int]:
        match entries[name]:
            case ('coords', (x, y)):
                return x, y

            case ('from', (base, dx, dy)):
                bx, by = coords(base, entries)
                return bx + dx, by + dy

            case ('between', (a, b)):
                ax, ay = coords(a, entries)
                bx, by = coords(b, entries)

                return (ax + bx) // 2, (ay + by) // 2

            case _:
                raise ValueError(entries[name])


def solve_1(entries: dict[str, tuple]):
    x, y = coords('SHOVEL', entries)

    return f'{x},{y}'


def solve_2(entries: dict[str, tuple]):
    # TODO: Gaussian elimination

    pass


if __name__ == '__main__':
    entries = parse_input('input.txt')

    print(f'Task 1: {solve_1(entries)}')
    print(f'Task 2: {solve_2(entries)}')
