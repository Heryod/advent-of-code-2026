from collections import Counter

path = "roygbv"
robot_path = ""

with open("data.txt") as f:
    for line in f:
        robot_path += line.strip()

last_index = 0
total_moves = 0

for char in robot_path:
    index = path.index(char)
    total_moves += (index - last_index) % 6 or 6
    last_index = index

print(total_moves)

available_moves = Counter(robot_path)
current_pos = 0
total_moves = 0
best_path = ""

while sum(available_moves.values()) > 0:
    best_move = ""
    best_distance = -1

    for char, count in available_moves.items():
        if count > 0:
            index = path.index(char)
            distance = (index - current_pos) % 6 or 6

            if distance > best_distance:
                best_distance = distance
                best_move = char

    available_moves[best_move] -= 1
    total_moves += best_distance
    current_pos = path.index(best_move)
    best_path += best_move

print(total_moves)
# print(best_path)
