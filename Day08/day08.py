with open('input.txt', 'r') as inputFile:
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

def find_seed_num(seed_len, index):
    #print("incoming index", index)
    if index <= seed_len:
        return index
    
    index = index - seed_len
    n = 0
    while index > 0:
        n += 1
        index = index - n
    
    index = n - index 
    #print("new index", index, n)
    return find_seed_num(seed_len, index)
        

def part_two():
    seed = lines[0].split(" ")[1]
    p_start = int(lines[1].split(" ")[2]) + 100000000000000
    p_end = int(lines[2].split(" ")[2])
    print(seed, p_start, p_end)

    seed_len = len(seed)

    output = ''.join([seed[find_seed_num(seed_len, i) - 1] for i in range(p_start, p_start + p_end)])
    print(output)



part_one()
part_two()
