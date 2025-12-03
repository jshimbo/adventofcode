import re


def chksubstr(substring, string):
    if not len(string) % len(substring):
        subs = re.findall(substring, string)
        if len(subs) >= 2 and float(len(subs)) == (len(string) / len(substring)):
            print(subs, string, "✅")
            return True
        else:
            # print(subs, string, "")
            return False
    else:
        return False


def isvalid(id):
    id = id.strip()

    if len(id) < 2:
        return 0

    for i in range(0, len(id) // 2):
        substr = id[: i + 1]
        if chksubstr(substr, id):
            return int(id)

    return 0


def solve2(ranges):
    answer = 0

    for r in ranges:
        start, end = r.split("-")
        for id in range(int(start), int(end) + 1):
            answer += isvalid(str(id))

    return answer


def main():
    with open(0) as f:
        ranges = f.readline().split(",")

    # print("Answer to part 1:", solve1(ranges))
    print("Answer to part 2:", solve2(ranges))


if __name__ == "__main__":
    main()
