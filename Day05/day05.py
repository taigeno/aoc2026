from itertools import product, combinations
import re

with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def process_button(button):
    if button == "bksp" or button == "oct":
        return (button, 0)
    elif button.find("->") != -1:
        return ("replace", button.split("->"))
    elif button[0] == "*":
        return ("multiply", int(button[1:]))
    elif button[0] == "/":
        return ("divide", int(button[1:]))
    else:
        return ("append", int(button))

def parse_line():
    buttons = []
    for button in lines[0].split(" "):
        button = button[1:-1]
        print(button)
        buttons.append(process_button(button))
    return buttons

def check_perm(perm):
    #print(perm)
    num = 0
    
    for button in perm:
        num = push_button(button, num)
    return num
    
def push_button(button, num):
    #print(f"Current number: {num}, processing button: {button}")
    if button[0] == "append":
        num = num * 10 + button[1]
    elif button[0] == "multiply":
        num *= button[1]
    elif button[0] == "divide":
        num //= button[1]
    elif button[0] == "replace":
        num_str = str(num)
        num_str = re.sub(button[1][0], button[1][1], num_str)
        num = int(num_str)
    elif button[0] == "bksp":
        num //= 10
    elif button[0] == "oct":
        num = int(oct(num)[2:])
    return num

def part_one():
    numbers = set()
    buttons = parse_line()
    print(buttons)
    for i in range(1, 4):
        for j in product(buttons, repeat=i):
            numbers.add(check_perm(j))
    print(sorted(numbers))
    print(sum(numbers))

def part_two():
    final_numbers = set()
    buttons = parse_line()

    current_numbers = set()
    temp_numbers = set()
    current_numbers.add(0)
    while len(current_numbers) > 0:
        temp_numbers.clear()
        for button in buttons:
            for number in current_numbers:
                new_number = push_button(button, number)
                if len(str(new_number)) > 4:
                    continue
                if new_number not in final_numbers:
                    temp_numbers.add(new_number)
                final_numbers.add(new_number)
        current_numbers = temp_numbers.copy()
    print(sum(final_numbers))

part_one()
part_two()
