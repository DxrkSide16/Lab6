print("Input:")
cells = {}
for _ in range(3):
    line = input()
    cell = ""
    value = ""
    space_found = False
    for ch in line:
        if ch != " " and not space_found:
            cell += ch
        elif ch == " " and not space_found:
            space_found = True
        elif space_found:
            value += ch
    key = (cell[0], cell[1:])
    cells[key] = value

print("Output:")
for k in cells:
    print(k, cells[k])
