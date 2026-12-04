from functools import cache
from itertools import permutations

lines_old = []

with open("data.txt", encoding="UTF-8") as f:
    for line in f:
        lines_old.append(line.strip())

lines = ["".join(lines_old)]


@cache
def generate_variants(signs):
    return set("".join(x) for x in permutations(signs))


def check_is_correct(pattern, word):
    pattern_len = len(pattern)
    for i in range(len(word)):
        if word[i] != "?" and pattern[i % pattern_len] != word[i]:
            return False
    return True


total_sum = 0

for line in lines:
    if not line:
        continue

    max_size = len(line)
    values = sorted(set(sign for sign in line if sign != "?"))

    if not values:
        total_sum += 1
        continue

    min_size = len(values)
    combination = {"".join(values)}

    found = False
    for i in range(min_size, max_size + 1):
        for item in combination:
            variants = generate_variants(item)

            for variant in variants:
                if check_is_correct(variant, line):
                    total_sum += len(variant)
                    found = True
                    break

            if found:
                break

        if found:
            break

        combination = {
            "".join(sorted(item + letter)) for item in combination for letter in values
        }

print(total_sum)
