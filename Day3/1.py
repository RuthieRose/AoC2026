forest = []
width = 0
height = 0
count = 0

f = open("Day3/input.txt", "r")


for line in f: 
    line = line.strip()
    row = []
    width = len(line)
    for i in range(0,width):
        char = line[i]
        row.append(char)
    forest.append(row)
    height += 1

# assume each hash can be the top left corner, look ahead to find hashes on the right, bottom and corners

for a in range(0,height):
    for b in range(0,width):
        print(f"Checking left corner row {a}, column {b}")
        if forest[a][b] == '#':
            print(f"Left corner is {forest[a][b]}")
            # check for a right corner match
            for i in range(b+1,width):
                print(f"Checking right corner row {a}, column {i}")
                if forest[a][i] == '#':
                    print(f"Right corner is {forest[a][i]}")
                    # check down for a left corner match
                    v = i - b + a
                    if v < height:
                        if forest[v][b] == '#':
                            # check for a diagonal corner match
                            if forest[v][i] == '#': 
                                count += 1
                                print(f"SQUARE {count} ==============================")
                                print(f"top left corner is row {a} column {b}")
                                print(f"top right corner is row {a} column {i}")
                                print(f"bottom left corner is row {v} column {b}")
                                print(f"bottom right corner is row {v} column {i}")


print(count)

