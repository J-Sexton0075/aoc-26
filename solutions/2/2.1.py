with open('solutions/2/2.input') as file:
    data = file.read().rstrip()

pattern = ['r','o','y','g','b','v']
total = 0
current = 0

for i in data:
    diff = pattern.index(i) - current
    step_diff = diff % 6 if diff % 6 != 0 else 6
    current = (current + diff) % 6 
    total += step_diff

print(total)    


