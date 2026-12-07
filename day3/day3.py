
import copy

filepath = "day3.txt"
# filepath = "test.txt"
# filepath = "test2.txt"

input = []
with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        input.append(line.strip())

# why are we counting squares again ......
# print(input)

# coords_keys = ['topleft', 'topright', 'botleft', 'botright']
# def make_new_coords_dict():
#     return {'topleft':(), 'topright':(), 'botleft':(), 'botright':(), 'xdist':0, 'ydist':0}

# def make_new_with_point(point):
#     return {'topleft':point, 'topright':(), 'botleft':(), 'botright':(), 'xdist':0, 'ydist':0}

# def check_which_one(coords):
#     for x in coords_keys:
#         if len(coords[x]) == 0:
#             return x
#     return 'all_full'

# def check_if_dist_fits(newpoint, coords):
#     put_at = check_which_one(coords)
    
#     if put_at == "topleft": # this is the first corner
#         coords[put_at] = newpoint
#         return coords, make_new_with_point(newpoint)
    
#     elif put_at == "topright": # this is the 2nd corner
#         cur_x, cur_y = coords["topleft"]
#         next_x, next_y = newpoint

#         if cur_x == next_x: # they are in the same row. correct
#             coords[put_at] = newpoint
#             coords['xdist'] = (next_y - cur_y)
#             return coords, make_new_with_point(newpoint)

#         else:
#             return coords, make_new_with_point(newpoint)

#     elif put_at == "botleft": # this is the 3rd corner
#         topleft_x, topleft_y = coords["topleft"]
#         topright_x, topright_y = coords["topright"]
#         next_x, next_y = newpoint

#         if topleft_y == next_y: # they are in the same column. correct
#             ## but ydist must equal to xdist first
#             ydist = (next_x - topleft_x)
#             if ydist == coords["xdist"]:
#                 coords[put_at] = newpoint
#                 coords['ydist'] = (next_x - topleft_x)
#                 return coords, make_new_with_point(newpoint)

#             else:
#                 return coords, make_new_with_point(newpoint)

#         else:
#             return coords, make_new_with_point(newpoint)

#     elif put_at == "botright":
#         topleft_x, topleft_y = coords["topleft"]
#         next_x, next_y = newpoint

#         if (next_y-topleft_y) == coords['xdist'] and (next_x-topleft_x) == coords['ydist']: # correct point
#             coords[put_at] = newpoint
#             return coords, make_new_with_point(newpoint)

#         else:
#             return coords, make_new_with_point(newpoint)

#     else: # all_full
#         new_coords = make_new_coords_dict()
#         new_coords["topleft"] = newpoint
#         return coords, new_coords    

# def is_full(coords):
#     return check_which_one(coords) == "all_full"

# squares = []
# tree = '#'

# coords = make_new_coords_dict()
# possible_squares = [coords]

# for row in range(len(input)):
#     for col in range(len(input[row])):
#         item = input[row][col]
#         point = (row, col)

#         if item == tree:
            
#             # print(possible_squares)
#             for possible in list(possible_squares):
#                 og, new = check_if_dist_fits(point, dict(possible))

#                 # print(f"new: {new}")

#                 if og not in possible_squares:
#                     possible_squares.append(og)

#                 if new not in possible_squares:
#                     possible_squares.append(new)

#                 if is_full(og):
#                     if og not in squares:
#                         squares.append(og)

#         # this to check and make sure it is running hahahaha
#         print(len(possible_squares))

# # print(possible_squares)
# print(len(squares)) # ok the answer is 309

# welcome to can't tell if my code is hanging 
# because the for loop is taking a long time to run 
# or because i infinite looped it
# my potato laptop cannot handle this levels of computation

# somebody is going to do this in one line. but that is not me.

## for checking aaahhhhh
# for x in squares:
#     print(x)

## part 2
import math

funny_keys = ['top', 'left', 'right', 'bot']
def make_funny_square():
    return {'top':(), 'left':(), 'right':(), 'bot':(), 'diag1':0, 'diag2':0}

def make_funny_with_point(point):
    return {'top':point, 'left':(), 'right':(), 'bot':(), 'diag1':0, 'diag2':0}

def check_funny_one(coords):
    for x in funny_keys:
        if len(coords[x]) == 0:
            return x
    return 'all_full'

def calc_c(x,y):
    a = abs(x[0]-y[0])
    b = abs(x[1]-y[1])
    a2 = a ** 2
    b2 = b ** 2
    return math.sqrt(a2+b2)

def check_if_funny_fits(newpoint, coords):
    put_at = check_funny_one(coords)

    if put_at == "top":
        coords[put_at] = newpoint
        return coords, make_funny_with_point(newpoint)

    elif put_at == "left":
        top = coords["top"]
        coords[put_at] = newpoint
        coords["diag1"] = calc_c(top, newpoint)
        return coords, make_funny_with_point(newpoint)

    elif put_at == "right":
        top = coords["top"]
        diag2 = calc_c(top, newpoint)

        if coords["diag1"] == diag2:
            coords[put_at] = newpoint
            coords["diag2"] = diag2
            return coords, make_funny_with_point(newpoint)

        else:
            return coords, make_funny_with_point(newpoint)

    elif put_at == "bot":
        left = coords["left"]
        right = coords["right"]

        calcdiag1 = calc_c(newpoint, left)
        calcdiag2 = calc_c(newpoint, right)

        if calcdiag1 == calcdiag2 and calcdiag1 == coords["diag1"]:
            coords[put_at] = newpoint
            return coords, make_funny_with_point(newpoint)

        else:
            return coords, make_funny_with_point(newpoint)

    else:
        new_coords = make_funny_square()
        new_coords["top"] = newpoint
        return coords, new_coords

def is_full2(coords):
    return check_funny_one(coords) == "all_full"

funny = []
tree = '#'

coords = make_funny_square()
possible_funny = [coords]

for row in range(len(input)):
    for col in range(len(input[row])):
        item = input[row][col]
        point = (row, col)

        if item == tree:
            
            # print(possible_funny)
            for possible in list(possible_funny):
                og, new = check_if_funny_fits(point, dict(possible))

                # print(f"new: {new}")

                if og not in possible_funny:
                    possible_funny.append(og)

                if new not in possible_funny:
                    possible_funny.append(new)

                if is_full2(og):
                    if og not in funny:
                        funny.append(og)

        # this to check and make sure it is running hahahaha
        print(len(possible_funny))

# print(possible_squares)
print(len(funny)) # ok the answer is 1012

# print(f"total: {len(squares)+len(funny)}")
# total is 309 + 1012 = 1321