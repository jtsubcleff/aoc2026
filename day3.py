grid = []
with open("day3in.txt", "r") as file:
    grid = [line.strip() for line in file.readlines()]

numsquares = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        for k in range(j+1, len(grid[i])):
            try:
                numsquares += int(grid[i][j] + grid[i][k] + grid[i+k-j][j] + grid[i+k-j][k] == "####")
            except:
                pass
print("Part 1: ", numsquares)

numsquares = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == ".":
            continue
        for ii in range(i, j+i+1):
            for jj in range(j+1, min(len(grid),len(grid[i])-ii+j)):
                if grid[ii][jj] == ".":
                    continue
                if grid[i+jj-j][j+i-ii] == ".":
                    continue
                if grid[ii+jj-j][jj+i-ii] == "#":
                    numsquares += 1
print("Part 2: ", numsquares)
