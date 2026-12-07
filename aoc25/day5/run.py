with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

fresh_range = []
fresh_ingredients = []

### PART 1
# for i in range(len(inputs)):
#     if '-' in inputs[i]:
#         start,end = inputs[i].split('-')
#         fresh_range.append((int(start), int(end)))

# fresh_range.sort()
# print(fresh_range)

# for j in range(len(inputs)):
#     if '-' not in inputs[j] and inputs[j] != "":
#         ingredient = int(inputs[j])

#         for k in range(len(fresh_range)):
#             if fresh_range[k][0] <= ingredient <= fresh_range[k][1]:
#                 fresh_ingredients.append(ingredient)
#                 break

# print(len(fresh_ingredients))

### PART 2
for i in range(len(inputs)):
    if '-' in inputs[i]:
        start, end = inputs[i].split('-')
        fresh_range.append((int(start), int(end)))

fresh_range.sort()
# print(fresh_range)

new_fresh_range = [fresh_range[0]]

for j in range(1, len(fresh_range)):
    start0, end0 = new_fresh_range[-1]
    start1, end1 = fresh_range[j]

    # print(start0, end0, start1, end1)

    if start0 <= start1 and end1 <= end0:
        print("ignore", new_fresh_range)
    
    elif start0 <= start1 <= end0 and end0 < end1:
        new_fresh_range[-1] = (start0, end1)
        print("update range", new_fresh_range)
    
    elif end0 < start1:
        new_fresh_range.append((start1, end1))
        print("new range", new_fresh_range)


num_fresh = 0
for x in new_fresh_range:
    num_fresh += x[1]-x[0]+1

print(new_fresh_range, num_fresh)