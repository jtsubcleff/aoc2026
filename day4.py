barcodes = []
with open("day4in.txt") as file:
    barcodes = [line.strip() for line in file.readlines()]

def checkeq(printed, code):
    for i in range(len(code)):
        if code[i] == "?":
            continue
        if printed[i%len(printed)] == "?":
            printed= printed[:i%len(printed)] + code[i] + printed[i%len(printed)+1:]
            continue
        if code[i] == printed[i%len(printed)]:
            continue
        return False
    #print(printed, code)
    return True
longcode = ""
n = 0
for code in barcodes:
    longcode += code
    for i in range(len(code)):
        if checkeq(code[:i+1], code):
            n += i+1
            break

print("part 1:", n)
n = 0
for i in range(len(longcode)):
        if checkeq(longcode[:i+1], longcode):
            n += i+1
            break

print("part 2:", n)