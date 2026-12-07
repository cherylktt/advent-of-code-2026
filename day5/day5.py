
filepath = "day5.txt"
# filepath = "test.txt"

with open(filepath, "r", encoding="utf-8") as f:
    input = f.read().split(" ")

# print(input)

# this lowkey a calculator
import math
def to_octal(n):
    if n == 0:
        return 0
    
    result = 0
    place = 1
    
    while n > 0:
        n, digit = divmod(n, 8)
        result += digit * place
        place *= 10
    
    return result

def press_key(button, display):
    # display is a str

    new_display = ""
    if button == "[bksp]":
        if len(display) > 1:
            new_display = display[0:len(display)-1]
        elif len(display) <= 1:
            new_display = "0"

    elif button == "[oct]":
        new_display = str(to_octal(int(display)))

    elif len(button) == 6: # [A->B]
        a = button[1]
        b = button[4]
        for x in display:
            if x == a:
                new_display += b
            else:
                new_display += x

    elif button[1] == "/": # [/A]
        divideby = button[2]
        new_display = str(math.floor(int(display)/int(divideby)))

    elif button[1] == "*": # [*A]
        multby = button[2]
        new_display = str(int(display) * int(multby))

    else: # [A]
        if display == "0":
            new_display = button[1]
        else:
            new_display = display + button[1]
    return new_display

num = []

start = "0"
for x in input:
    out = press_key(x, start)
    if int(out) not in num:
        num.append(int(out))

start = "0"
for x in input:
    out1 = press_key(x, start)
    for y in input:
        out2 = press_key(y, out1)
        if int(out2) not in num:
            num.append(int(out2))

start = "0"
for x in input:
    out1 = press_key(x, start)
    for y in input:
        out2 = press_key(y, out1)
        for z in input:
            out3 = press_key(z, out2)
            if int(out3) not in num:
                num.append(int(out3))

# print(num)
print(sum(num))

## part 2

# what.
# bfs
from collections import deque
num2 = ["0"]
next = deque(["0"])

while next:
    v = next.popleft()
    for x in input:
        out = press_key(x, v)
        if len(out) > 4:
            continue
        if out not in num2:
            num2.append(out)
            next.append(out)

# print(num2)
print(sum(int(x) for x in num2))