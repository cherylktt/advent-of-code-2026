def check_invalid(sequence):
    digit = sequence[0]
    for i in range(1, len(sequence)):
        if sequence[i] != digit:
            return False
    return True

with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split(',')

invalid = []

# inputs = ["998-1012"]

for i in range(len(inputs)):
    inputs[i] = inputs[i].split('-')
    
    start = int(inputs[i][0])
    end = int(inputs[i][1])

    for x in range(start, end+1):
        print(f"number: {x}")
        number = str(x)

        for j in range(2, len(number)+1):
            if len(number) % j == 0:
                print(f"length: {j}")

                num_splits = j
                split_length = len(number) // j
                print(f"num splits: {num_splits}, split length: {split_length}")

                sequence = []
                for k in range(0, len(number), split_length):
                    sequence.append(number[k:k+split_length])
                print(sequence)

                if check_invalid(sequence):
                    if x not in invalid:
                        invalid.append(x)

print(invalid, sum(invalid))