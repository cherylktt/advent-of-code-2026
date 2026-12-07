filepath = "day3.txt"
# filepath = "test.txt"
# filepath = "test2.txt"

input = []
with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        input.append(line.strip())

# asked claude how to make it more efficient:
# so instead of doing an eternal for loop
# find 2 points and then just actively hunt for trees

trees = {(r, c) for r, line in enumerate(input) for c, ch in enumerate(line) if ch == '#'}

straight = 0
tilted = 0

for (x1, y1) in trees:
    for (x2, y2) in trees:
        if (x1, y1) == (x2, y2):
            continue

        dx, dy = x2 - x1, y2 - y1
        # rotate the edge vector 90 degrees to find the other two corners
        p3 = (x2 - dy, y2 + dx)
        p4 = (x1 - dy, y1 + dx)

        if p3 in trees and p4 in trees:
            if dx == 0 or dy == 0:
                straight += 1
            else:
                tilted += 1

# each square is found once per edge, always rotating the same direction -> 4 times
straight //= 4
tilted //= 4

print(straight, tilted, straight + tilted)