
filepath = "day4.txt"
# filepath = "test.txt"
# filepath = "test2.txt"

input = []
with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        input.append(line.strip())

def match_letter(str1, str2):
    match = []
    while len(str2) < len(str1):
        str2 += "?" 
    for i in range(len(str1)):
        x = str1[i]
        y = str2[i]
        if x == y:
            match.append(True)
        elif x == '?' or y == '?':
            match.append(True)
        else:
            match.append(False)
    
    # print(f"comparing {str1} and {str2} - {all(match)}")
    return all(match)

def find_possible_patterns(instruction):
    pattern_found = []
    for i in range(1, len(instruction)+1):
        pattern = instruction[:i]
        # print(f"pattern: {pattern}, 0:{i}")
        
        for j in range(i, len(instruction)+1, i):
            matching = match_letter(instruction[:i], instruction[j:j+i])
        
            if matching and pattern not in pattern_found:
                # print("adding")
                pattern_found.append(pattern)
                # print(pattern_found)
        
            if not matching:
                if pattern in pattern_found:
                    # print(f"removing {pattern}")
                    pattern_found.remove(pattern)
                    # print(pattern_found)
                break
    return pattern_found

def checking_pattern(pattern, instruction):
    i = len(pattern)
    pattern_works = True
    possible = []
    for x in range(i, len(instruction)+1, i):
        next = instruction[x:x+i]

        possible = [a for a in pattern]
        future = [a for a in next]

        # print(possible, future)

        while len(future) < len(possible):
            future.append('?')

        for y in range(len(possible)):
            # print(f"compare {possible[y]} and {future[y]}")
            if possible[y] == future[y]:
                continue

            elif possible[y] != '?' and future[y] == '?':
                continue

            elif possible[y] == '?' and future[y] != '?':
                possible[y] = future[y]

            else:
                pattern_works = False
                break

        pattern = possible
        # print(pattern)
    return pattern_works, "".join(x for x in possible)
            
# input = ["o??v???y"]

ans = []
for instruction in input:
    pattern_found = find_possible_patterns(instruction)     
    # print(f"input: {instruction} - {pattern_found}")

    for pattern in pattern_found:
        works, possible = checking_pattern(pattern, instruction)
        if works:
            ans.append(possible)
            break

# print(ans)

num = sum(len(x) for x in ans)
print(num) # 8148

## part 2 everything is one line
joined_input = "".join(x for x in input)
# print(joined_input)

pattern_found = find_possible_patterns(joined_input)
# print(f"pattern found: {pattern_found}")

for pattern in pattern_found:
    works, possible = checking_pattern(pattern, joined_input)
    if works:
        print(len(possible)) # 1705
        break