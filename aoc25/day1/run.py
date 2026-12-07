with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

for i in range(len(inputs)):
    inputs[i] = (inputs[i][0],  int(inputs[i][1:]))

# inputs = [('R', 1000), ('L', 339)]

start = 50
pointer = 50
password = 0

print(f"start: {start}")

for i in range(len(inputs)):
    previous = pointer
    direction = inputs[i][0]
    value = inputs[i][1]

    num_clicks = value // 100
    password += num_clicks

    change = value % 100
    
    if direction == 'L':
        pointer -= change
    elif direction == 'R':
        pointer += change
    
    if pointer == 0:
        if previous != 0:
            password += 1
            print("\tcheck1", inputs[i], pointer, password)
    
    elif pointer < 0:
        pointer += 100
        if previous != 0:
            password += 1
            print("\tcheck2", inputs[i], pointer, password)
    
    elif pointer > 99:
        pointer -= 100
        if previous != 0:
            password += 1
            print("\tcheck3", inputs[i], pointer, password)
        
    print(f"{''.join([inputs[i][0], str(inputs[i][1])])}:", pointer, password)
    
print(password)