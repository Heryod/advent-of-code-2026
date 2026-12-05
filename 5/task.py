from dataclasses import dataclass

lines = []

with open("data.txt", encoding="UTF-8") as f:
    for line in f:
        lines.append(line.strip())

# print(len(lines))


@dataclass
class fancy_microwave:
    value: int = 0

    def appends(self, n):
        if self.value == 0:
            self.value = n
        else:
            self.value = int(str(self.value) + str(n))

    def multiply(self, n):
        self.value *= n

    def divide(self, n):
        self.value //= n

    def replace(self, old, new):
        self.value = int(str(self.value).replace(str(old), str(new)))

    def octan(self):
        self.value = int(format(self.value, "o"))

    def backspace(self):
        self.value //= 10


def press_button(a, button):
    button = button.strip()

    instruction = button[1:-1]
    if "->" in instruction:
        old, new = instruction.split("->", 1)
        a.replace(int(old), int(new))
    elif instruction.startswith("*"):
        a.multiply(int(instruction[1:]))
    elif instruction.startswith("/"):
        a.divide(int(instruction[1:]))
    elif instruction == "oct":
        a.octan()
    elif instruction == "bksp":
        a.backspace()
    else:
        a.appends(int(instruction))


reachable = {0}
frontier = [0]

while frontier:
    value = frontier.pop()
    for button in lines:
        a = fancy_microwave(value)
        press_button(a, button)
        next_value = a.value if a.value <= 9999 else value
        if next_value not in reachable:
            reachable.add(next_value)
            frontier.append(next_value)

print(sum(reachable))
