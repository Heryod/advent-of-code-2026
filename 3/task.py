lines = []

with open("data.txt", encoding="UTF-8") as f:
    for line in f:
        lines.append(line.strip())


def check_current_square(i, j):
    total = 0

    for size in range(1, min(len(lines) - i, len(lines[i]) - j)):

        if (
            lines[i][j] == "#"
            and lines[i][j + size] == "#"
            and lines[i + size][j] == "#"
            and lines[i + size][j + size] == "#"
        ):
            total += 1

    return total


total_squares = 0

for i in range(len(lines)):
    for j in range(len(lines[i])):
        if lines[i][j] == "#":
            total_squares += check_current_square(i, j)

print(total_squares)

trees = set()

for i in range(len(lines)):
    for j in range(len(lines[i])):
        if lines[i][j] == "#":
            trees.add((i, j))


def check_squares():
    total = 0

    for x1, y1 in trees:
        for x2, y2 in trees:

            if (x1, y1) == (x2, y2):
                continue

            dx = x2 - x1
            dy = y2 - y1

            for sign in (-1, 1):
                x3 = x1 - sign * dy
                y3 = y1 + sign * dx

                x4 = x2 - sign * dy
                y4 = y2 + sign * dx

                if (x3, y3) in trees and (x4, y4) in trees:
                    total += 1

    return total // 8


print(check_squares())
