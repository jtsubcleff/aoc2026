lines = []
with open("day6in.txt", "r") as file:
    lines = [line.strip() for line in file.readlines()]
d = {}
for line in lines:
    light = int(line.split("-")[0])
    connections = [int(a) for a in line.split("-")[1].split(",")]
    d[light] = d.get(light, set())
    for conn in connections:
        d[conn] = d.get(conn,set())
        d[light].add(conn)
        d[conn].add(light)

sidelen = int(len(d) ** 0.5)

def manhattan_circle(start, dist):
    seen = set([start])
    layer = set([start])
    for _ in range(dist):
        l2 = set()
        for l in layer:
            for c in d[l]:
                if c not in seen:
                    l2.add(c)
                seen.add(c)
        layer = l2
    return layer
corners = []
for light in d:
    if len(d[light]) == 2:
        corners.append(light)

c0 = manhattan_circle(corners[0],sidelen-1)
c1 = manhattan_circle(corners[1],sidelen-1)
c2 = manhattan_circle(corners[2],sidelen-1)
c3 = manhattan_circle(corners[3],sidelen-1)

print("Part 1:", c0.intersection(c1,c2,c3).pop())

def distance(source, target):
    for i in range(sidelen):
        if target in manhattan_circle(source, i):
            return i

def go_one_direction(start, dir, dist):
    cur = start
    seen = set(d[start])
    seen.remove(dir)
    seen.add(start)
    
    for _ in range(dist):
        seen.add(cur)
        for c in d[cur]:
            if c not in seen:
                cur = c
            else:
                seen = seen.union(d[c])
    return cur

def find_candidate_coords(source, target, source_coords):
    dist = distance(source, target)
    dirstowardstarget = []
    for c in d[source]:
        if distance(c,target) < dist:
            dirstowardstarget.append(c)

    helper = d[dirstowardstarget[0]].intersection(d[dirstowardstarget[1]])
    helper.remove(source)
    help = helper.pop()

    directions = ()
    for i in range(dist+1):
        for j in range(dist-i+1):
            a = go_one_direction(source,dirstowardstarget[0],i)
            c = go_one_direction(dirstowardstarget[1], help, i)
            b = go_one_direction(a,c,j)
            if b == target:
                directions = (i,j)
    i,j = source_coords
    x,y = directions
    return {(i+x, j+y), (i+x, j-y), (i-x, j+y), (i-x, j-y), (i+y, j+x), (i+y, j-x), (i-y, j+x), (i-y, j-x)}

# my given coordinates
can_coords_1 = find_candidate_coords(1, 2026, (47,30))
can_coords_2 = find_candidate_coords(2, 2026, (29,59))
can_coords_3 = find_candidate_coords(3, 2026, (56,35))

print("Part 2:", can_coords_1.intersection(can_coords_2, can_coords_3).pop())
