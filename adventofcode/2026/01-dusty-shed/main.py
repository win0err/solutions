from collections import Counter
from math import prod


def parse_input(filename):
    with open(filename) as file:
        return Counter(int(line) for line in file)


def solve_1(nums: Counter[int]):
    return prod(num for num, _ in nums.most_common(3))


def solve_2(nums: Counter[int]):
    return prod(num for num, _ in nums.most_common()[-3:])


if __name__ == '__main__':
    nums = parse_input('input.txt')

    print(f'Task 1: {solve_1(nums)}')
    print(f'Task 2: {solve_2(nums)}')
