with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

### PART 1
# for i in range(len(inputs)):
#     inputs[i] = [x for x in inputs[i].split(' ') if x != '']

# answers = []
# operations = inputs[-1]

# for j in range(len(operations)):

#     if operations[j] == "*":
#         value = 1
#         for k in range(len(inputs)-1):
#             value *= int(inputs[k][j])
#         answers.append(value)
    
#     elif operations[j] == "+":
#         value = 0
#         for k in range(len(inputs)-1):
#             value += int(inputs[k][j])
#         answers.append(value)

### PART 2
def longest_number(values):
    longest = len(values[0])
    for i in range(1, len(values)):
        if len(values[i]) > longest:
            longest = len(values[i])
    return longest


def add_padding(values, padding_ref, longest):
    for i in range(len(padding_ref)):
        for j in range(len(padding_ref[i])):
        
            if padding_ref[i][j] != "":
        
                if padding_ref[i][j] in values:
                    current_value_idx = values.index(padding_ref[i][j])
                    print(padding_ref[i][j])
        
                    if len(padding_ref[i][j]) < longest:
                        missing = longest - len(padding_ref[i][j])
                        print(padding_ref[i][j], "missing", missing)

                        incr = 1
                        while missing > 0:

                            # print(padding_ref[i][j-2:j+3])

                            # check if the space is before
                            if j != 0 and padding_ref[i][j-incr] == "":
                                values[current_value_idx] = "#" + values[current_value_idx]
                                padding_ref[i][j-incr] = "." # update to know its been used
                                # print("v", values)
                                missing -= 1
                                incr += 1

                            # check if the space is after
                            elif j != len(padding_ref[0]) and padding_ref[i][j+incr] == "":
                                values[current_value_idx] = values[current_value_idx] + "#"
                                padding_ref[i][j+incr] = "." # update to know its been used
                                # print("v", values)
                                missing -= 1
                                incr += 1
                            
                            # else:
                            #     print("break loop", missing)
                            #     break
                        
                            # print(padding_ref[i][j-2:j+3])
    return values

def get_new_values(longest, with_padding):
    new_values = []
    for idx in range(longest-1, -1, -1):
        number = ""
        for x in range(len(with_padding)):
            if with_padding[x][idx] != "#":
                number += with_padding[x][idx]
        new_values.append(int(number))
    return new_values

numbers = []
for i in range(len(inputs)-1):
    numbers.append([x for x in inputs[i].split(' ') if x != ''])
operations = [x for x in inputs[-1].split(' ') if x != '']

padding = []
for i in range(len(inputs)-1):
    padding.append(inputs[i].split(" "))

print(len(numbers[0]), len(numbers[1]), len(numbers[2]), len(numbers[3]))

# print(numbers)
# print(padding)

answers = []

for j in range(len(operations)):

    values = [numbers[0][j], numbers[1][j], numbers[2][j], numbers[3][j]]
    print(values)

    longest = longest_number(values)
    with_padding = add_padding(values, padding, longest)
    print(with_padding)

    new_values = get_new_values(longest, with_padding)
    print(new_values)

    if operations[j] == "*":
        value = 1
        for l in range(len(new_values)):
            value *= new_values[l]
        answers.append(value)
        
    elif operations[j] == "+":
        value = 0
        for l in range(len(new_values)):
            value += new_values[l]
        answers.append(value)
    
    print("\n")

print(sum(answers))


# the error is that my padding loop only checks the first instance of that number appearing. so if the same number appears twice it will try and ref the first apperance which is why the padding becomes wrong.