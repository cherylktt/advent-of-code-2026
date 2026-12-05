
filepath = "day1.txt"
# filepath = "test.txt"

input = []
with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        input.append(line.strip())

int_input = [int(x) for x in input]
freq_dict = {}

for x in int_input:
    if x not in freq_dict:
        freq_dict[x] = 0
    freq_dict[x] += 1

sorted_dict = dict(sorted(freq_dict.items(), key=lambda item: item[1], reverse=True))
# print(sorted_dict)

ids_by_freq = list(sorted_dict.keys())
three_most_common = ids_by_freq[:3]
print(three_most_common)
print(three_most_common[0] * three_most_common[1] * three_most_common[2])

## part 2
three_least_common = ids_by_freq[-3:]
print(three_least_common)
print(three_least_common[0] * three_least_common[1] * three_least_common[2])
