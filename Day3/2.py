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
# assume each hash can be the top corner
# for rotation, it exists on a plane
# strategy: 
## increment to the right. keep first count
## proceed down. keep second count
## when a hash is reached, check for next two points by proceeding with first count
## then pivot and proceed second count. if that point is a hash, continue again to get the fourth corner

for a in range(0,height):
    for b in range(0,width):
        print(f"Checking left corner row {a}, column {b}")
        # top corner loop
        if forest[a][b] == '#':
            print(f"Left corner is {forest[a][b]}")
            print(f"============== row is {a}")
            print(f"============== column is {b}")
            # check for a right corner match on a plane
            # keep horizontal plane count && check for right bound
            first_count = 0
            while b + first_count < width-1:
                first_count += 1
                # now we start the pivot
                pivot_count = 0
                while a + pivot_count < height-1:
                    pivot_count += 1
                    if forest[a+pivot_count][b+first_count] == '#':
                        print(f"Second corner is {forest[a+pivot_count][b+first_count]}")
                        print(f"============== row is {b + first_count}")
                        print(f"============== column is {a + pivot_count}")
                        # check for third corner on the plane
                        # first continue with the first count 
                        if a + pivot_count + first_count < height:
                            if b + first_count - pivot_count >= 0:
                                if forest[a + pivot_count + first_count][b+first_count-pivot_count] == '#':
                                    print(f"Third corner is {forest[a + pivot_count + first_count][b+first_count-pivot_count]}")
                                    print(f"============== row is {b+first_count-pivot_count}")
                                    print(f"============== column is {a + pivot_count + first_count}")
                                    if b - pivot_count >= 0:
                                        if forest[a + first_count][b - pivot_count] == '#':
                                            count += 1
                                            print(f"SQUARE {count} ==============================")
                                            print(f"Third corner is {forest[a + first_count][b-pivot_count]}")
                                            print(f"============== row is {b-pivot_count}")
                                            print(f"============== column is {a + first_count}")


print(count)

