with open ("test.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

start_idx = inputs[0].index('S')
print(start_idx)

### PART 1
beams = [start_idx]
num_splits = 0

# its bfs

# 7
# 6,8 [1]
# 6,8
# 5,7,9 [1+2 = 3]
# 5,7,9
# 4,6,8,10 [1+2+3 = 6]
# 4,6,8,10
# 3,5,7,8,9,11 [1+2+3+3 = 9]
# 3,5,7,8,9,11
# 2,4,6,7,8,10,12 [1+2+3+3+4 = 13]
# 2,4,6,7,8,10,12
# 1,3,4,5,6,7,10,11,13 [1+2+3+3+4+3 = 16]
# 1,3,4,5,6,7,10,11,13
# 0,2,4,6,8,10,11,12,14 [1+2+3+3+4+3+5 = 21]
# 0,2,4,6,8,10,11,12,14

for i in range(1, len(inputs)):
    new_beams = []
    for beam_idx in beams:

        if inputs[i][beam_idx] == "^":
            num_splits += 1

            left = beam_idx-1
            right = beam_idx+1
            if left not in new_beams:
                new_beams.append(left)
            if right not in new_beams:
                new_beams.append(right)
        
        else:
            if beam_idx not in new_beams:
                new_beams.append(beam_idx)
    
    if new_beams == []:
        new_beams = beams
    beams = new_beams
    print(beams, num_splits)
    
print(num_splits)
print(beams)

### PART 2

## this is kinda like dfs
# [7,6,6,5,5,4,4,3,3,2,2,1,1,0,0]
# [7,6,6,5,5,4,4,3,3,2,2,1,1,2,2]
# [7,6,6,5,5,4,4,3,3,2,2,3,3,2,2]
# [7,6,6,5,5,4,4,3,3,2,2,3,3,4,4]
# [7,6,6,5,5,4,4,3,3,2,2,3,3,4,4]
# [7,6,6,5,5,4,4,3,3,4,4,4,4,4,4]
# [7,6,6,5,5,4,4,5,5,4,4,4,4,4,4]
# [7,6,6,5,5,4,4,5,5,6,6, ]


# try and get all the possible paths

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.key = key