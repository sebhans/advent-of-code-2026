def slurp(filename: str) -> list[str]:
    with open(filename) as f: return [line.rstrip("\n") for line in f.readlines()]

def parse_map(lines: list[str]) -> list[list[str]]:
    return [list(line) for line in lines]

def print_map(matrix: list[list[str]]) -> None:
    for line in matrix:
        print(''.join(line))
