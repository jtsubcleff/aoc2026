distance = 0
d = {}
waypoints = "roygbv"
with open("day2in.txt", "r") as file:
    line = file.read().strip()
    current = 0
    for c in line:
        d[c] = d.get(c,0)+1
        added = (waypoints[current+1:] + waypoints[:current+1]).index(c) + 1
        distance += added
        current = waypoints.index(c)
print("Part 1: ", distance)
dist2 = 0
last = "r"
for c in "rvbgyo":
    if c in d:
        a = (waypoints.index(c) - waypoints.index(last)) % 6
        dist2 += a
        if a == 0:
            dist2 += 6
        last = c
        dist2 += 6 * (d[c]-1)


print("Part 2: ", dist2)


