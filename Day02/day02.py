with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

start = 'r'
order = ['r','o','y','g','b','v']

def distance(start, end):
    if start == end:
        return len(order)
    else:
        return (order.index(end) - order.index(start))%len(order)

distances = {o: distance(start, o) for o in order}

def part_one():
    dist = 0
    last = start
    for char in lines[0]:
        dist += distance(last, char)
        last = char
    print(dist)

def part_two():
    chars = list(lines[0])
    chars.sort(key=lambda val: distances[val[0]], reverse=True)

    dist = 0
    last = start
    for char in chars:
        dist += distance(last, char)
        last = char
    print(dist)

part_one()
part_two()
