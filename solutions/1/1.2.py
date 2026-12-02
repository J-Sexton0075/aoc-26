from collections import Counter

with open('solutions/1/1.input') as file:
    data = [line.rstrip() for line in file]

total = 1
for i in [t[0] for t in Counter(data).most_common()[-3:]] :
    total *= int(i)

print(total)