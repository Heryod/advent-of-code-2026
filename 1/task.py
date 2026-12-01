from collections import Counter

lines = []

with open("data.txt") as f:
    for line in f:
        lines.append(int(line.strip()))

counts = Counter(lines)
most_common = counts.most_common()

a, b, c = [n for n, _ in most_common[:3]]

print(a * b * c)

# part 2
a, b, c = [n for n, _ in most_common[-3:]]
print(a * b * c)
