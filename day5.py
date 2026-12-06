buttons = []

with open("day5in.txt", "r") as file:
    buttons = file.read().strip().split()

def process_button(button, number):
    button = button.strip()[1:-1]
    if button[0] == "*":
        return str(number * int(button[1:]))
    if button[0] == "/":
        return str(number // int(button[1:]))
    if "->" in button:
        left = button[:button.index("-")]
        right = button[button.index(">")+1:]
        return str(number).replace(left, right)
    if button == "oct":
        return oct(number)[2:]
    if button == "bksp":
        return str(number)[:-1]
    return str(number) + button

s = set([0])

for i in range(3):
    a = s.copy()
    for num in a:
        for button in buttons:
            n = process_button(button,num)
            if n:
                s.add(int(n)) 
print("Day 1: ", sum(s))

s = set([0])

while True:
    a = s.copy()
    for num in a:
        for button in buttons:
            n = process_button(button,num)
            if 0 < len(n) < 5:
                s.add(int(n))
    if s == a:
        break
print("Day 2: ", sum(s))
