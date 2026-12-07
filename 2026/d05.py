# 1. Global

SUMS: set[str] = set()


class Node:
    def __init__(self, value: str, children: list["Node"] | None = None):
        self.value = value
        self.children = children if children is not None else []

    def __repr__(self) -> str:
        return f"Node(value={self.value}, children={self.children})"


def press_button(value: str, button: str) -> str:
    result: str = ""

    if not value:
        raise ValueError("Value cannot be falsy")

    if button == "bksp":
        if int(value) and len(value) > 1:
            result = str(int(value[:-1]))
        else:
            result = "0"
    elif button == "oct":
        result = format(int(value), "o")
    elif button[0] == "*":
        multiplicand = int(button[1:])
        result = str(int(value) * multiplicand)
    elif button[0] == "/":
        divisor = int(button[1:])
        result = str(int(value) // divisor)
    elif "->" in button:
        chars = button.split("->")
        result = str(int(value.replace(chars[0], chars[1])))
    else:
        result = str(int(value + button))

    if not result or (int(result) < 1 and len(result) != 1):
        raise ValueError("Value is funky")

    SUMS.add(result)

    return result


def get_next_values(value: str, buttons: list[str]) -> list[str]:
    result: list[str] = []

    for b in buttons:
        result.append(press_button(value, b))

    return result


def build_tree(value: str, buttons: list[str], depth: int, limit: int) -> Node:
    node: Node = Node(value)

    if depth < limit:
        for child_value in get_next_values(value, buttons):
            child_node = build_tree(child_value, buttons, depth + 1, limit)
            node.children.append(child_node)

    return node


def solve1(lines: list[str], limit: int) -> int:
    result = 0

    for line in lines:
        buttons = line.split()
        clean_buttons: list[str] = []
        for b in buttons:
            button = b[1:-1]
            clean_buttons.append(button)

        tree: Node = build_tree("0", clean_buttons, depth=0, limit=limit)

        s2: list[int] = []
        for s in SUMS:
            s2.append(int(s))
        result = sum(s2)

    return result


def main():
    input_file = "input/d05.txt"
    # input_file = 0
    with open(input_file) as f:
        lines = f.readlines()

    print("Answer to part 1:", solve1(lines, 3))
    # print("Answer to part 2:", solve2(lines))


if __name__ == "__main__":
    main()
