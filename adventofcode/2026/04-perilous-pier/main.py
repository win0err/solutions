def parse_input(filename):
    with open(filename) as file:
        return [line.strip() for line in file]


def calc_instr(barcode: str):
    for pattern_len in range(1, len(barcode)):
        if all(
                len(set(barcode[offset::pattern_len]) - {'?'}) <= 1
                for offset in range(pattern_len)
        ):
            return pattern_len

    return len(barcode)



def solve_1(barcodes: list[str]):
    return sum(calc_instr(barcode) for barcode in barcodes)


def solve_2(barcodes: list[str]):
    return calc_instr(''.join(barcodes))


if __name__ == '__main__':
    barcodes = parse_input('input.txt')

    print(f'Task 1: {solve_1(barcodes)}')
    print(f'Task 2: {solve_2(barcodes)}')
