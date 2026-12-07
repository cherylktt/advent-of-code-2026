def get_adjacent_positions(i, j, n_rows, n_cols):

    adjacent = []
    if i == 0 and j == 0: # top left
        adjacent = [(i,j+1), (i+1,j), (i+1,j+1)]
    
    elif i == 0 and j == n_cols-1: # top right
        adjacent = [(i,j-1), (i+1,j-1), (i+1,j)]
    
    elif i == n_rows-1 and j == 0: # bottom left
        adjacent = [(i-1,j), (i-1,j+1), (i,j+1)]
    
    elif i == n_rows-1 and j == n_cols-1: # bottom right
        adjacent = [(i-1,j-1), (i-1,j), (i,j-1)]

    elif i == 0 : # first row
        adjacent = [(i,j-1), (i,j+1), (i+1,j-1), (i+1,j), (i+1,j+1)]
    
    elif i == n_rows-1: # last row
        adjacent = [(i-1,j-1), (i-1,j), (i-1,j+1), (i,j-1), (i,j+1)]
    
    elif j == 0: # first col
        adjacent = [(i-1,j), (i-1,j+1), (i,j+1), (i+1,j), (i+1,j+1)]
    
    elif j == n_cols-1: # last col
        adjacent = [(i-1,j-1), (i-1,j), (i,j-1), (i+1,j-1), (i+1,j)]
    
    else:
        adjacent = [(i-1,j-1), (i-1,j), (i-1,j+1), (i,j-1), (i,j+1), (i+1,j-1), (i+1,j), (i+1,j+1)]
    
    return adjacent

def check_paper_roll(position, grid):
    x,y = position # x is row, y is col
    if grid[x][y] == "@":
        return True
    else:
        return False

def update_grid(grid, removable):
    for remove in removable:
        x,y = remove
        grid[x] = grid[x][:y] + "." + grid[x][y+1:]
    return grid

with open ("input.txt", "r", encoding="utf-8") as f:
    inputs = f.read().split('\n')

# print(inputs)

n_rows = len(inputs)
n_cols = len(inputs[0])

# print(n_rows, n_cols)

accessible = 0

repeat = True

while repeat:
    round_accessible = 0
    removable = []
    for i in range(n_rows):
        for j in range(n_cols):
            if inputs[i][j] == "@":
                rolls = 0
                adjacent = get_adjacent_positions(i, j, n_cols, n_rows)
                for pos in adjacent:
                    rolls = rolls + 1 if check_paper_roll(pos, inputs) else rolls + 0
                
                if rolls < 4:
                    accessible += 1
                    round_accessible += 1
                    removable.append((i,j))
   
    print(accessible, round_accessible)
    if round_accessible == 0 :
        repeat = False
    
    else:
        inputs = update_grid(inputs, removable)

    
print(accessible)