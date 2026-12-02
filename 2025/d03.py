def solve(banks: list[str], cell_size: int) -> int:
    jolts = 0

    for bank in banks:
        bank = bank.strip()
        bank_size = len(bank)
        battery= ""
        left = 0

        while len(battery) < cell_size:
            right = bank_size - cell_size + len(battery)
            if right < left:
                return -1
            elif right >= bank_size:
                return -2

            high_water_value = -1
            new_left = -1

            for i in range(left, right+1):
                cell = int(bank[i])
                if cell > high_water_value:
                    new_left = i
                    high_water_value = cell

            battery += bank[new_left]
            left = new_left + 1

        jolts += int(battery)

    return jolts

def main():
    with open("input/d03.txt") as f:
        banks = f.readlines()

    print("Answer to part 1:", solve(banks, 2))
    print("Answer to part 2:", solve(banks, 12))


if __name__ == "__main__":
    main()
