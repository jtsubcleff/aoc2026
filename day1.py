d = {}
with open("day1in.txt", "r") as file:
    for line in file.readlines():
        d[int(line)] = d.get(int(line), 0) + 1

s = sorted(d.items(), reverse=True, key = (lambda x : x[1]))

print("Part 1: ", s[0][0]*s[1][0]*s[2][0])
print("Part 2: ", s[-1][0]*s[-2][0]*s[-3][0])