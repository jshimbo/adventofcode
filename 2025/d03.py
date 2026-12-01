def solve1(banks):
    jolts = 0
    for bank in banks:
        bank = bank.strip()

        left = 0
        right = 0

        for i, cell in enumerate(bank):
            cell = int(cell)
            if cell > left and i < (len(bank) - 1):
                left = cell
                right = 0
                continue
            if cell > right:
                right = cell

        jolts += left * 10 + right

    return jolts


def main():
    with open(0) as f:
        banks = f.readlines()

    print("Answer to part 1:", solve1(banks))
    # print("Answer to part 2:", solve2(banks))


if __name__ == "__main__":
    main()
