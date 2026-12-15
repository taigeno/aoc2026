with open('test.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def execute_line(start, line):
    #print("before", start)
    t = line.split(" = ")[1]
    f = t.split(" if ")

    if len(f) > 1:
        compare = f[1].split(" ")
        if compare[1] == "<":
            if start >= int(compare[2]):
                return start
        elif compare[1] == ">":
            if start <= int(compare[2]):
                return start

    ins = f[0].split(" ")
    if ins[1] == "+":
        start += int(ins[2])
    elif ins[1] == "-":
        start = int(ins[0]) - start

    #print("after", start)
    return start

def part_one():
    start = 507
    for line in lines:
        start = execute_line(start, line)

    print(start)
    pass

def get_inputs(number, line):
    #print("your number", number)
    inputs = set()
    t = line.split(" = ")[1]
    f = t.split(" if ")

    # no if statement, straight apply
    if len(f) == 1:
        ins = f[0].split(" ")
        if ins[1] == "+":
            inputs.add(number - int(ins[2]))
        elif ins[1] == "-":
            inputs.add(int(ins[0]) - number)

        return inputs

    # if there's an if statement do two things
    # 1. take original numbers and include if they're out of bounds
    # 2. apply the math and then include if they're within bounds

    compare = f[1].split(" ")
    if compare[1] == "<":
        if number >= int(compare[2]):
            inputs.add(number)
    elif compare[1] == ">":
        if number <= int(compare[2]):
            inputs.add(number)

    # apply
    ins = f[0].split(" ")
    if ins[1] == "+":
        number -= int(ins[2])
    elif ins[1] == "-":
        number = int(ins[0]) - number

    # check if within bounds
    if compare[1] == "<":
        if number < int(compare[2]):
            inputs.add(number)
    elif compare[1] == ">":
        if number > int(compare[2]):
            inputs.add(number)

    #print("after", inputs)
    return inputs

def part_two():
    numbers = set()
    numbers.add(2026)
    for line in reversed(lines):
        print("you are on line", line)
        new_numbers = set()
        for number in numbers:
            new_numbers.update(get_inputs(number, line))
        numbers = new_numbers
        print(numbers)

    print(numbers)
    print(len(numbers))

part_one()
part_two()
