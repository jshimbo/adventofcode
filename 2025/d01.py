import math


def solve2(lines):
    pos = 50
    pw = 0
    limit = 100

    turns = [int(l.strip().replace("L", "-").replace("R", "")) for l in lines]

    for turn in turns:

        pw += abs(turn) // limit

        mod_turn = math.fmod(turn, limit)

        if mod_turn < 0 and abs(mod_turn) > pos and pos:
            pw += 1
        elif mod_turn > 0 and (mod_turn + pos > limit) and pos:
            pw += 1
        pos = (pos + turn) % limit
        if pos == 0:
            pw += 1

    return pw


def solve1(lines):
    pos = 50
    pw = 0
    limit = 100
    for l in lines:
        num = int(l.strip().replace("L", "-").replace("R", ""))

        pos = (pos + num) % limit

        if pos == 0:
            pw += 1
    return pw


def main():
    input_file = "input/d01.txt"
    with open(input_file) as f:
        lines = f.readlines()

    print("Answer to part 1:", solve1(lines))
    print("Answer to part 2:", solve2(lines))


if __name__ == "__main__":
    main()
