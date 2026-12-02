r,o,y,g,b,v= 'r','o','y','g','b','v'

waypoints = [r,o,y,g,b,v]

instructions = { r: 0, o: 0, y: 0, g: 0, b: 0, v: 0 }

r_next = [o,y,g,b,v,r]
o_next = [y,g,b,v,r,o]
y_next = [g,b,v,r,o,y]
g_next = [b,v,r,o,y,g]
b_next = [v,r,o,y,g,b]
v_next = [r,o,y,g,b,v]

position = 0

f = open("Day2/input.txt", "r")

for line in f: 
    line = line.strip()
    len_instructions = len(line)
    while len(waypoints) < len_instructions * 6:
        waypoints.extend(waypoints[0:6])
    #print(waypoints)


# create a dict for the number of each type of instruction
    for i in range(0,len_instructions):
        next_instruction = line[i]
        val = instructions.get(next_instruction)
        val = val + 1
        instructions.update({next_instruction: val})

        # check for 0s at the beginning

    for i in range(0,6):
        curr = r_next[i]
        val = instructions.get(curr)
        if val == 0:
            del instructions[curr]


# determine furthest distance between current position and next instruction

    while len(instructions) > 0: 
        print('starting point for instructions', instructions)

        color_curr = waypoints[position]

        found_next_position = False

        p = 5

        while found_next_position is False and p > 0:
            # check instructions for furthest possible color, reduce by 1 and/or delete if 0
            # move position to the next color
            if color_curr == v:
                color_next = v_next
            if color_curr == r:
                color_next = r_next
            if color_curr == o:
                color_next = o_next
            if color_curr == y:
                color_next = y_next
            if color_curr == g:
                color_next = g_next
            if color_curr == b:
                color_next = b_next
            
            check_instructions_for = color_next[p]
            print("checking for next instruction =====>", check_instructions_for)

            if check_instructions_for in instructions:
                val = instructions.get(check_instructions_for)
                print("found next instruction===================", check_instructions_for,instructions,v)
                val = val - 1 
                if val == 0: 
                    del instructions[check_instructions_for]
                else:
                    instructions.update({check_instructions_for:val})
                
                count = color_next.index(check_instructions_for) + 1
                position = position + count
                print(f"Current color is {color_curr} and the next available instruction that is furthest away is {check_instructions_for} as evidenced by {color_next}")
                print(f"Moved starting position of {position - count} by count {count} to {position}")
                print("END ROUND--------------------------------------------------")
                found_next_position = True
            else: 
                p -= 1
                print("p is now ", p)

        
            
print(position)


    

