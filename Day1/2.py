IDs = {}

f = open("Day1/input.txt", "r")


for line in f: 
    line = line.strip()
    n = int(line)
    if n in IDs:
        v = IDs.get(n)
        v = v+1
        IDs.update({n:v})
    else:
        IDs.update({n:1})


items = IDs.items()
sorted_IDs = sorted(items, key=lambda item: item[1], reverse=True)
print(sorted_IDs)
rank1 = sorted_IDs.pop()
rank1value = rank1[0]
rank2 = sorted_IDs.pop()
rank2value = rank2[0]
rank3 = sorted_IDs.pop()
rank3value = rank3[0]
print(rank1value * rank2value * rank3value)