import numpy as np

eqs_x = []
eqs_y = []
vars = []
def add_to_vars(*vs):
    for v in vs:
        if v not in vars:
            vars.append(v)

with open("day7in.txt", "r") as file:
    for line in file.readlines():
        line = line.strip().split()
        lhs = line[0]
        if "at" in line:
            eqs_x.append(((lhs, 1), eval(line[-1])[0]))
            eqs_y.append(((lhs, 1), eval(line[-1])[1]))
            add_to_vars(line[0])
        if "from" in line:
            eqs_x.append(((lhs, 1), (line[-1], -1), eval(line[-3])[0]))
            eqs_y.append(((lhs, 1), (line[-1], -1), eval(line[-3])[1]))
            add_to_vars(lhs, line[-1])
        if "between" in line:
            eqs_x.append(((lhs, -1), (line[-1], 0.5), (line[-3], 0.5), 0))
            eqs_y.append(((lhs, -1), (line[-1], 0.5), (line[-3], 0.5), 0))
            add_to_vars(lhs, line[-1], line[-3])

system_of_equations_x = []
bx = []
for eq in eqs_x:
    row = [0]*len(vars)
    for var,coef in eq[:-1]:
        row[vars.index(var)] = coef
    bx.append(eq[-1])
    system_of_equations_x.append(row)

Ax= np.array(system_of_equations_x)
bx = np.array(bx)


system_of_equations_y = []
by = []
for eq in eqs_y:
    row = [0]*len(vars)
    for var,coef in eq[:-1]:
        row[vars.index(var)] = coef
    by.append(eq[-1])
    system_of_equations_y.append(row)

Ay= np.array(system_of_equations_y)
by = np.array(by)

# solve coords separately 
x,_,_,_ = np.linalg.lstsq(Ax, bx)
y,_,_,_ = np.linalg.lstsq(Ay, by)

print("Part 1: ")
idx = vars.index("SHOVEL")
print(x[idx],y[idx])

print("Part 2: ")
idx = vars.index("X")
print(f"{x[idx]},{y[idx]}")
