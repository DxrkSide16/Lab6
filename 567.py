print("Input:")
line1 = input()
line2 = input()

nums1 = [0]*len(line1)
count1 = 0
current = ""
for i in range(len(line1)):
    ch = line1[i]
    if ch != " ":
        current += ch
    else:
        if current != "":
            nums1[count1] = int(current)
            count1 += 1
            current = ""
if current != "":
    nums1[count1] = int(current)
    count1 += 1

nums2 = [0]*len(line2)
count2 = 0
current = ""
for i in range(len(line2)):
    ch = line2[i]
    if ch != " ":
        current += ch
    else:
        if current != "":
            nums2[count2] = int(current)
            count2 += 1
            current = ""
if current != "":
    nums2[count2] = int(current)
    count2 += 1

output = [0]*count1
out_count = 0
i = 0
while i < count1:
    n = nums1[i]
    j = 0
    while j < count2:
        if n == nums2[j]:
            k = 0
            already = False
            while k < out_count:
                if output[k] == n:
                    already = True
                    break
                k += 1
            if not already:
                output[out_count] = n
                out_count += 1
            break
        j += 1
    i += 1

print("Output:")
i = 0
while i < out_count:
    print(output[i], end=" ")
    i += 1
print()
