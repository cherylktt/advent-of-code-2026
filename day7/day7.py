
filepath = "day7.txt"
# filepath = "test.txt"
# filepath = "test2.txt"

input = []
with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        input.append(line.strip())

# why is it coordinates again
MAPPING = {}

def go_find(target, input):
    for x in input:
        x_list = x.split(' ')
        if x_list[0] == target:
            return x

def find_similar(inst, target, input):
    return

def check_instr(instr, input):
    if 'at' in instr: # E is at 10379,13888
        item = instr.split(' is')[0]
        sent = instr.split('at ')[1].split(',')
        if item not in MAPPING:
            MAPPING[item] = (int(sent[0]), int(sent[1]))

    if 'from' in instr: # B is +17,-161 from A
        item = instr.split(' is ')[0]
        sent = instr.split(' is ')[1].split(' from ')[0].split(',')
        target = instr.split(' is ')[1].split(' from ')[1]

        if target not in MAPPING:
            found = go_find(target, input)
            check_instr(found, input)
            
        target_x, target_y = MAPPING[target]
        action_x, action_y = sent
        if '+' in action_x:
            item_x = target_x + int(action_x.split('+')[1])
        elif '-' in action_x:
            item_x = target_x - int(action_x.split('-')[1])
        if '+' in action_y:
            item_y = target_y + int(action_y.split('+')[1])
        elif '-' in action_y:
            item_y = target_y - int(action_y.split('-')[1])

        MAPPING[item] = (item_x, item_y)

    if 'between' in instr: # SHOVEL is between F and C
        item = instr.split(' is')[0]
        sent = instr.split('between ')[1].split(' and ')

        target1, target2 = sent
        if target1 not in MAPPING:
            found = go_find(target1, input)
            check_instr(found, input)

        if target2 not in MAPPING:
            found = go_find(target2, input)
            check_instr(found, input)

        x1, y1 = MAPPING[target1]
        x2, y2 = MAPPING[target2]
        item_x = int(x1 + ((x2-x1)/2))
        item_y = int(y1 + ((y2-y1)/2))

        MAPPING[item] = (item_x, item_y)

def find(target):
    start = ""
    for x in input:
        if target in x:
            start = x
    print(start)

    check_instr(start, input)
    lookingfor = MAPPING[target]
    print(lookingfor)

find('SHOVEL')

# part 2
find('X') # this gives error lmao what

# ok well i looked at the text file and 
# X is between GWSP and NGNWH
# NBG is between GWSP and NGNWH
# so X is NBG
# then RTDM is -217,-170 from NBG
# RTDM is -217,-170 from FDSR
# FDSR is between SHNCNW and PCSH

# so um hm.
