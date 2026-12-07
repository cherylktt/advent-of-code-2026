with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

total_joltage = []
for i in range(len(inputs)):
    print(inputs[i])

    if len(inputs[i]) == 12:
        total_joltage.append(int(inputs[i]))
    
    elif len(inputs[i]) > 12:
        numbers = []

        largest_joltage = []
        start = 0
        for j in range(11, -1, -1):
            end = len(inputs[i])-j

            choose = []
            for k in range(start, end):
                choose.append((int(inputs[i][k]), k))
            
            # print(choose)

            largest = choose[0][0]
            idx = choose[0][1]
            for l in range(1, len(choose)):
                if choose[l][0] > largest:
                    largest = choose[l][0]
                    idx = choose[l][1]
            
            start = idx+1
            largest_joltage.append(str(largest))
            # print(largest_joltage)
    total_joltage.append(int(''.join(largest_joltage)))
    print(total_joltage)

print(total_joltage, sum(total_joltage))
