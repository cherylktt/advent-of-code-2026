
filepath = "day6.txt"
filepath = "test.txt"
# filepath = "test2.txt"

input = []
with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        input.append(line.strip())

def convert_to_dict(input):
    connections = {}
    for x in input:
        node, edges = x.split("-")
        edges_list = edges.split(",")

        if node not in connections:
            connections[node] = []

        for y in edges_list:
            if y not in connections[node]:
                connections[node].append(y)

            if y not in connections:
                connections[y] = [node]
            else:
                connections[y].append(node)

    return connections

def filter_inner_dict(original):
    inner = {x:y for x,y in original.items() if len(y) == 4}
    # print(len(inner))

    while len(inner) > 1:
        new_inner = {}
        inner_keys = list(inner.keys())
        for node, edges in inner.items():
            new_inner[node] = [x for x in edges if x in inner_keys]
            
        inner = {x:y for x,y in new_inner.items() if len(y) == 4}
        # print(len(inner))
    return inner

connections = convert_to_dict(input)
# print(len(connections))

inner = filter_inner_dict(connections)
print(inner)


# part 2
# the logic is i choose one corner randomly, name it A(0,0)
# then i find another corner along the same edge, name it B(0,N-1)

# for every point (i,j),
# dist from A = i+j
# dist from B = i+(N-1-j)

# solve
# 2i = (distA - j) + (distB - N + 1 + j)
# i = (distA + distB - (N-1))/2
# j = (distA - distB + (N-1))/2

# so now every point has a position relative to A and B
# then find out where 1,2 and 3 is
# use that to shift the relative position to the actual coords
# use that same shift on idx 2026



