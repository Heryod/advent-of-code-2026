import re

with open("data.txt", encoding="UTF-8") as f:
    lines = [line.strip() for line in f]

patterns = {
    "at": re.compile(r"([A-Z]+) is at (-?\d+),(-?\d+)"),
    "relative": re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)"),
    "between": re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"),
}

dimension_map = {}


def at(id, x, y):
    dimension_map[id] = (int(x), int(y))


def relative(id, x, y, rel_id):
    rel_x, rel_y = dimension_map[rel_id]

    x = rel_x + int(x)
    y = rel_y + int(y)

    dimension_map[id] = (x, y)


def between(id, rel_id1, rel_id2):
    x1, y1 = dimension_map[rel_id1]
    x2, y2 = dimension_map[rel_id2]

    x = (x1 + x2) / 2
    y = (y1 + y2) / 2

    dimension_map[id] = (x, y)


actions = {
    "at": at,
    "relative": relative,
    "between": between,
}


while lines:
    remaining = []

    for line in lines:
        for action, pattern in patterns.items():
            if match := pattern.fullmatch(line):
                values = match.groups()

                try:
                    actions[action](*values)
                except KeyError:
                    remaining.append(line)

                break

    if len(remaining) == len(lines):
        print(*remaining, sep="\n")
        break

    lines = remaining


print(dimension_map["SHOVEL"])
