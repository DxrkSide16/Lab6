print("Input:")
n_raw = input()
n = 0
i = 0
while i < len(n_raw):
    n = n * 10 + (ord(n_raw[i]) - ord('0'))
    i += 1

eng_words = [""] * n
lat_words = [""] * n

i = 0
while i < n:
    line = input()
    j = 0
    word = ""
    while j < len(line):
        if line[j] == " " and j+2 < len(line) and line[j+1] == "-" and line[j+2] == " ":
            break
        word += line[j]
        j += 1
    eng_words[i] = word
    j += 3
    lat_words[i] = ""
    while j < len(line):
        lat_words[i] += line[j]
        j += 1
    i += 1

lat_list = []
eng_list = []

i = 0
while i < n:
    current = ""
    j = 0
    while j <= len(lat_words[i]):
        if j == len(lat_words[i]) or lat_words[i][j] == ',':
            start = 0
            while start < len(current) and current[start] == ' ':
                start += 1
            end = len(current) - 1
            while end >= start and current[end] == ' ':
                end -= 1
            lat_word = ""
            k = start
            while k <= end:
                lat_word += current[k]
                k += 1
            if lat_word != "":
                found = False
                l = 0
                while l < len(lat_list):
                    if lat_list[l] == lat_word:
                        eng_list[l] += ", " + eng_words[i]
                        found = True
                        break
                    l += 1
                if not found:
                    lat_list.append(lat_word)
                    eng_list.append(eng_words[i])
            current = ""
            j += 1
        else:
            current += lat_words[i][j]
            j += 1
    i += 1

i = 0
while i < len(lat_list):
    j = i + 1
    while j < len(lat_list):
        swap = False
        k = 0
        while k < len(lat_list[i]) and k < len(lat_list[j]):
            if ord(lat_list[i][k]) > ord(lat_list[j][k]):
                swap = True
                break
            elif ord(lat_list[i][k]) < ord(lat_list[j][k]):
                break
            k += 1
        if not swap and len(lat_list[i]) > len(lat_list[j]) and k == len(lat_list[j]):
            swap = True
        if swap:
            temp = lat_list[i]
            lat_list[i] = lat_list[j]
            lat_list[j] = temp
            temp2 = eng_list[i]
            eng_list[i] = eng_list[j]
            eng_list[j] = temp2
        j += 1
    i += 1

print("Output:")
print(len(lat_list))
i = 0
while i < len(lat_list):
    print(lat_list[i], "-", eng_list[i])
    i += 1
