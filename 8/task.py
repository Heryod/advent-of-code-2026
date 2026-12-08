lines = []

with open("test_data.txt", encoding="UTF-8") as f:
    lines = [line.strip() for line in f]

seed = lines[0].split()[1]
password_start = int(lines[1].split()[2]) + 100
password_length = int(lines[2].split()[2])
# print(seed, password_length, password_start)

password = seed
i = 0

while len(password) < password_start + password_length:
    frag = password[i : i + i + 1]

    password += frag[::-1]
    i += 1

# print(password[password_start - 1 : password_start + password_length - 1])
print(password)
