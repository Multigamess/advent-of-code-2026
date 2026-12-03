## part 1

def rep(c):
    if c == "r":
        return 0
    elif c == "o":
        return 1
    elif c == "y":
        return 2
    elif c == "g":
        return 3
    elif c == "b":
        return 4
    elif c == "v":
        return 5

instruction = ""

with open("day2.txt") as f:
    instruction = f.readline()

print(instruction)
pos = 0
distance = 0

for c in instruction:
    objective = rep(c)
    distance += objective - pos if objective > pos else 6 + objective - pos
    pos = objective

print(distance)

# part 2
def best(x):
    return [(- i + x)%6 for i in range(6)]

instructions = {}

for c in instruction:
    objective = rep(c)
    if objective in instructions:
        instructions[objective] = instructions[objective] + 1
    else:
        instructions[objective] = 1

distance2 = 0
N = len(instruction)
n_step = 0
pos = 0
while n_step < N:

    b = best(pos)
    obj = 0

    for s in b:
        if s in instructions and instructions[s] > 0:
            obj = s
            instructions[s] = instructions[s] - 1
            break

    distance2 += obj - pos if obj > pos else 6 + obj - pos
    pos = obj
    n_step+=1

print(distance2)

