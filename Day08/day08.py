with open('test.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def part_one():
    seed = lines[0].split(" ")[1]
    p_start = int(lines[1].split(" ")[2])
    p_end = int(lines[2].split(" ")[2])
    print(seed, p_start, p_end)

    p_len = p_start + p_end

    index = 0
    while len(seed) < p_len:
        print("start", seed, index)
        print(seed[index:index+1])
        seed = seed + ''.join(reversed(seed[index:index+index+1]))
        index += 1
    
    print(seed[p_start - 1:p_start + p_end - 1])

def part_two():
    seed = lines[0].split(" ")[1]
    p_start = int(lines[1].split(" ")[2]) ## LOL + 100000000000000
    p_end = int(lines[2].split(" ")[2])
    print(seed, p_start, p_end)

    p_len = p_start + p_end

    size = 1
    while len(seed) < p_len:
        seed = seed[1:] + ''.join(reversed(seed[1:size + 1]))
        size += 1
    
    print(seed[p_start - 1:p_start + p_end - 1])

part_one()
part_two()
