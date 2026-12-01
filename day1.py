maxi = [-1, -2, -3]

counts = {-1: 0, -2: 0, -3: 0}

with open("day1.txt") as file:

    for line in file:
        current_id = int(line)
        print(current_id)
        if current_id in counts:
            counts[current_id] = counts[current_id] + 1
        else:
            counts[current_id] = 1

        if not current_id in maxi:
            i = min(range(3), key=lambda x: counts[maxi[x]])
            if counts[maxi[i]] < counts[current_id]:
                maxi[i] = current_id

print(maxi)

    


