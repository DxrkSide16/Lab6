print("Input:")
line = input()

max_len = len(line)
chars = [""] * max_len
counts = [0] * max_len
unique_count = 0

i = 0
while i < len(line):
    ch = line[i]
    j = 0
    found = False
    while j < unique_count:
        if chars[j] == ch:
            counts[j] += 1
            found = True
            break
        j += 1
    if not found:
        chars[unique_count] = ch
        counts[unique_count] = 1
        unique_count += 1
    i += 1

print("Output:")
i = 0
while i < unique_count:
    if counts[i] > 1:
        print(chars[i], counts[i])
    i += 1
