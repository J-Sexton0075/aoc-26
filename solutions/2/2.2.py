# Not the prettiest solution for this one but it is functional 
from collections import  deque

with open('solutions/2/2.input') as file:
    data = list(file.read().rstrip())

pattern = ['r','o','y','g','b','v']
total = 0
current = 0

def get_best(colour):
    d = deque(pattern)
    shift = (5-pattern.index(colour))
    d.rotate(shift)
    d.reverse()
    return list(d)

while len(data) > 0:
    best = get_best(pattern[current])
    bestFound = False
    bestIndex = 0
    while not bestFound:
        if best[bestIndex] in data:
            data.pop(data.index(best[bestIndex]))
            bestFound = True
        else:
            bestIndex += 1
    ## increment current to where we just move to 
    diff = pattern.index(best[bestIndex]) - current
    step_diff = diff % 6 if diff % 6 != 0 else 6 
    current = (current + diff) % 6
    total += step_diff



print(total)    


