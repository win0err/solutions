from functools import reduce
from itertools import product
from typing import Callable

type Button = Callable[[int], int]


def parse_input(filename):
    with open(filename) as file:
        ops: dict[str, Button] = {}

        for op in file.readline().strip().split():
            if op == '[bksp]':
                ops[op] = lambda n: n // 10
            elif op == '[oct]':
                ops[op] = lambda n: int(oct(n)[2:])
            elif '>' in op:
                ops[op] = lambda n, a=op[1], b=op[4]: int(str(n).replace(a, b))
            elif '/' in op:
                ops[op] = lambda n, d=int(op[2]): n // d
            elif '*' in op:
                ops[op] = lambda n, m=int(op[2]): n * m
            else:
                ops[op] = lambda n, digit=int(op[1]): n * 10 + digit

        return ops


def solve_1(buttons: dict[str, Button]):
    return sum({
        reduce(lambda acc, fn: fn(acc), ops, 0)
        for n in range(3)
        for ops in product(buttons.values(), repeat=n+1)
    })


def solve_2(buttons: dict[str, Button]) -> int:
    visited = bytearray(10000)
    stack = [0]

    while stack:
        acc = stack.pop()

        for fn in buttons.values():
            val = fn(acc)

            if val <= 9999 and not visited[val]:
                visited[val] = 1
                stack.append(val)

    return sum(i for i, seen in enumerate(visited) if seen)


if __name__ == '__main__':
    buttons = parse_input('input.txt')

    print(f'Task 1: {solve_1(buttons)}')
    print(f'Task 2: {solve_2(buttons)}')
