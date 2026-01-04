print("Input:")
line = input()

words = []
word_count = 0
current = ""
i = 0
while i < len(line):
    ch = line[i]
    if ch != " ":
        current += ch
    else:
        if current != "":
            words.append(current)
            word_count += 1
            current = ""
    i += 1
if current != "":
    words.append(current)
    word_count += 1

lengths = []
counts = []
len_count = 0
i = 0
while i < word_count:
    length = 0
    j = 0
    while j < len(words[i]):
        length += 1
        j += 1
    k = 0
    found = False
    while k < len_count:
        if lengths[k] == length:
            counts[k] += 1
            found = True
            break
        k += 1
    if not found:
        lengths.append(length)
        counts.append(1)
        len_count += 1
    i += 1

i = 0
while i < len_count:
    j = i + 1
    while j < len_count:
        if lengths[i] > lengths[j]:
            temp_len = lengths[i]
            lengths[i] = lengths[j]
            lengths[j] = temp_len
            temp_count = counts[i]
            counts[i] = counts[j]
            counts[j] = temp_count
        j += 1
    i += 1

print("Output:")
i = 0
while i < len_count:
    print(lengths[i], ":", counts[i])
    i += 1
