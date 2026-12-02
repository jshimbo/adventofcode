def solve2(program: str) -> int:

    waypoints: dict[str, int] = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    counts: dict[str, int] = {}

    one_lap = len(waypoints)
    distance = 0
    current = "r"

    for char in program:
        counts[char] = counts.get(char, 0) + 1

    path = ["r", "v", "b", "g", "y", "o"]
    for next in path:
        laps = counts.get(next, 0)
        if laps and laps > 0:
            x = waypoints.get(current)
            y = waypoints.get(next)
            if x == None or y == None:
                return -1
            delta = y - x
            if delta <= 0:
                delta += one_lap
            distance += delta + (laps - 1) * one_lap
            current = next
            counts[current] = 0

    return distance


def solve1(program: str) -> int:

    waypoints: dict[str, int] = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    one_lap = len(waypoints)
    distance = 0
    current = 0

    for p in program:
        next = waypoints.get(p)
        if next == None:
            return -1

        delta = next - current

        if delta <= 0:
            delta += one_lap

        distance += delta
        current = (current + delta) % one_lap

    return distance


def main():
    input_file = "input/d02.txt"
    with open(input_file) as f:
        lines = f.readlines()

    program = lines[0].strip()

    print("Answer to part 1:", solve1(program))
    print("Answer to part 2:", solve2(program))


if __name__ == "__main__":
    main()
