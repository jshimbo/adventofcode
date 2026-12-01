def solve2(lines: list[str]) -> int:
    result = 0
    counts: dict[int, int] = {}

    for l in lines:
        i = int(l)
        counts[i] = counts.get(i, 0) + 1

    sorted_counts = sorted(counts.items(), key=lambda item: item[1])

    top_three = sorted_counts[:3]

    result = 1
    for x, _ in top_three:
        result *= x

    return result


def solve1(lines: list[str]) -> int:
    result = 0

    counts: dict[int, int] = {}

    for l in lines:
        i = int(l)
        counts[i] = counts.get(i, 0) + 1

    sorted_counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)

    top_three = sorted_counts[:3]

    result = 1
    for x, _ in top_three:
        result *= x

    return result


def main():
    input_file = "input/d01.txt"
    with open(input_file) as f:
        lines = f.readlines()

    print("Answer to part 1:", solve1(lines))
    print("Answer to part 2:", solve2(lines))


if __name__ == "__main__":
    main()
