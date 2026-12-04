def solve1(lines: str) -> int:
    result = 0
    forest: set[tuple[int, int]] = set()

    height = len(lines)
    width = len(lines[0])

    for y, row in enumerate(lines):
        for x, col in enumerate(row):
            if col == "#":
                forest.add((x, y))

    square: set[tuple[int, int]] = set()
    sorted_forest = sorted(forest)
    for x, y in sorted_forest:
        dx = width - x
        dy = height - y
        if dx > 1 and dy > 1:
            if dx < dy:
                num_squares = width - x + 1
            else:
                num_squares = height - y + 1

            for i in range(1, num_squares):
                square = {(x, y)}
                square.add((x, y + i))
                square.add((x + i, y))
                square.add((x + i, y + i))
                if len(forest & square) == 4:
                    result += 1

    return result


def main():
    # input_file = "input/d03.txt"
    input_file = 0
    with open(input_file) as f:
        lines = f.readlines()

    print("Answer to part 1:", solve1(lines))
    # print("Answer to part 2:", solve2(program))


if __name__ == "__main__":
    main()
