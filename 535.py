print("Input:")
line = input()

nums = []
current = ""
for ch in line:
    if ch != " ":
        current += ch
    else:
        if current != "":
            nums.append(int(current))
            current = ""
if current != "":
    nums.append(int(current))

unique_nums = []
i = 0
while i < len(nums):
    n = nums[i]
    j = 0
    found = False
    while j < len(unique_nums):
        if unique_nums[j] == n:
            found = True
            break
        j += 1
    if not found:
        unique_nums.append(n)
    i += 1

for i in range(len(unique_nums)):
    for j in range(i+1, len(unique_nums)):
        if unique_nums[i] > unique_nums[j]:
            temp = unique_nums[i]
            unique_nums[i] = unique_nums[j]
            unique_nums[j] = temp

print("Output:")
for n in unique_nums:
    print(n, end=" ")
print()
