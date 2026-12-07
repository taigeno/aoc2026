with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def parse_line(line):
    indices = {}
    for i, char in enumerate(line):
        if char != "?":
            indices.setdefault(char, []).append(i)
    return indices


def num_works(indices, num):
    mods = {}

    for char, positions in indices.items():
        for pos in positions:
            mod = pos % num
            # setdefault records the first character seen at this remainder.
            if mods.setdefault(mod, char) != char:
                return False
    return True


def num_instructions(line):
    indices = parse_line(line)

    # At the very least, we need as many instructions as unique characters
    num = len(indices)

    # only contains "?"
    if num == 0:
        return 1

    while not num_works(indices, num):
        num += 1
    return num


def part_one():
    print(sum(num_instructions(line) for line in lines))


def part_two():
    print(num_instructions("".join(lines)))


part_one()
part_two()
