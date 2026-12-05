
filepath = "day2.txt"
# filepath = "test.txt"
# filepath = "test2.txt"

with open(filepath, "r", encoding="utf-8") as f:
    input = f.read()

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
program = [x for x in input]

## part 2 code to get the new program
freq_count = {}
for p in program:
    if p not in freq_count:
        freq_count[p] = 0
    freq_count[p] += 1

# print(freq_count)

remaining = len(program)
start = 'r'
rearanged = []

def get_distance(waypoints, start, end):
    x = waypoints.index(start)
    y = waypoints.index(end)

    if y > x:
        return y-x
    elif y==x:
        return len(waypoints)
    else:
        return (len(waypoints) - (x-y))

while remaining > 0:
    cur = start

    if freq_count[cur] > 0:
        rearanged.append(cur)
        freq_count[cur] -= 1

    else:
        leftovers = [x for x in list(freq_count.keys()) if x != cur]
        distances = {x: get_distance(waypoints, cur, x) for x in leftovers}
        sorted_dist = sorted(distances.items(), key=lambda item: item[1], reverse=True)

        for x in sorted_dist:
            point, dist = x
            cur = point
            if freq_count[cur] > 0:
                rearanged.append(cur)
                freq_count[cur] -= 1
                break

    remaining -= 1

print(f"rearanged: {rearanged}")
program = rearanged
##

cur = 0
distance = 0
for p in program:
    next = waypoints.index(p)
    if next > cur:
        distance += (next-cur)
    elif next == cur:
        distance += len(waypoints)
    else:
        distance += (len(waypoints) - (cur-next))
    cur = next

print(distance)

