with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

raw_numbers = []
for i in range(len(inputs)-1):
    raw_numbers.append([x for x in inputs[i].split(' ') if x != ''])

def longest_number(values):
    longest = len(values[0])
    for i in range(1, len(values)):
        if len(values[i]) > longest:
            longest = len(values[i])
    return longest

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
    numbers.append(inputs[i].split(' '))

print(numbers)

operations = [x for x in inputs[-1].split(' ') if x != '']

first_idx = 0
second_idx = 0
third_idx = 0
fourth_idx = 0

answers = []
for op_idx in range(len(operations)):
    print(op_idx, operations[op_idx])

    raw_values = [raw_numbers[i][op_idx] for i in range(len(raw_numbers))]
    print(raw_values)
    longest = longest_number(raw_values)
    print(longest)

    value = []

    first_numbers = numbers[0]
    second_numbers = numbers[1]
    third_numbers = numbers[2]
    fourth_numbers = numbers[3]

    first_number = ""
    second_number = ""
    third_number = ""
    fourth_number = ""
    
    while first_numbers[first_idx] == "":
        first_number += "#"
        first_idx += 1
    first_number += first_numbers[first_idx]
    first_idx += 1

    if len(first_number) < longest:
        missing = longest - len(first_number)
        while missing > 0:
            first_number += "#"
            first_idx += 1
            missing -= 1

    value.append(first_number)

    while second_numbers[second_idx] == "":
        second_number += "#"
        second_idx += 1
    second_number += second_numbers[second_idx]
    second_idx += 1

    if len(second_number) < longest:
        missing = longest - len(second_number)
        while missing > 0:
            second_number += "#"
            second_idx += 1
            missing -= 1

    value.append(second_number)

    while third_numbers[third_idx] == "":
        third_number += "#"
        third_idx += 1
    third_number += third_numbers[third_idx]
    third_idx += 1

    if len(third_number) < longest:
        missing = longest - len(third_number)
        while missing > 0:
            third_number += "#"
            third_idx += 1
            missing -= 1

    value.append(third_number)

    while fourth_numbers[fourth_idx] == "":
        fourth_number += "#"
        fourth_idx += 1
    fourth_number += fourth_numbers[fourth_idx]
    fourth_idx += 1

    if len(fourth_number) < longest:
        missing = longest - len(fourth_number)
        while missing > 0:
            fourth_number += "#"
            fourth_idx += 1
            missing -= 1
    
    value.append(fourth_number)
    
    # print(f"first: {first_number}, second: {second_number}, third: {third_number}")
    print(value)

    new_values = get_new_values(longest, value)
    print(new_values)

    if operations[op_idx] == "*":
        value = 1
        for l in range(len(new_values)):
            value *= new_values[l]
        answers.append(value)
        
    elif operations[op_idx] == "+":
        value = 0
        for l in range(len(new_values)):
            value += new_values[l]
        answers.append(value)
    
    print("\n")

print(sum(answers))

