from collections import Counter
import math

with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def part_one():
    a = [int(line) for line in lines]
    count = Counter(a)

    print(math.prod([key for key, _ in count.most_common(3)]))

def part_two():
    a = [int(line) for line in lines]
    count = Counter(a)

    print(count.most_common()[-3:])
    print(math.prod([key for key, _ in count.most_common()[-3:]]))

part_one()
part_two()
