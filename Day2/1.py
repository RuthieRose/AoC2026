r,o,y,g,b,v= 'r','o','y','g','b','v'

waypoints = [r,o,y,g,b,v]
position = 0

f = open("Day2/input.txt", "r")


for line in f: 
    line = line.strip()
    for i in range(0,len(line)):
        next_instruction = line[i]
        flag = False
        j = 1
        while j < 7 and flag is False:
            next_waypoint = position + j
            curr_range = len(waypoints)-1
            if next_waypoint > curr_range:
                waypoints.extend(waypoints[0:6])
            if waypoints[next_waypoint] == next_instruction:
                position = next_waypoint
                flag = True
            j+=1
            

print(position)


    

