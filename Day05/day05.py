from itertools import product, combinations
import re

with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def process_button(button):
    if button in {"bksp", "oct"}:
        return button, 0
    if "->" in button:
        before, after = button.split("->", maxsplit=1)
        return "replace", (before, after)
    if button.startswith("*"):
        return "multiply", int(button[1:])
    if button.startswith("/"):
        return "divide", int(button[1:])
    return "append", int(button)


def parse_line():
    return [
        process_button(button[1:-1])
        for button in lines[0].split()
    ]


def push_button(button, number):
    operation, value = button

    if operation == "append":
        return number * 10 + value
    if operation == "multiply":
        return number * value
    if operation == "divide":
        return number // value
    if operation == "replace":
        before, after = value
        return int(re.sub(before, after, str(number)))
    if operation == "bksp":
        return number // 10
    if operation == "oct":
        return int(oct(number)[2:])

    raise ValueError(f"Unknown button operation: {operation}")


def check_perm(permutation):
    number = 0
    for button in permutation:
        number = push_button(button, number)
    return number


def part_one():
    numbers = set()
    buttons = parse_line()

    for length in range(1, 4):
        numbers.update(
            check_perm(permutation)
            for permutation in product(buttons, repeat=length)
        )

    print(sorted(numbers))
    print(sum(numbers))


def part_two():
    final_numbers = {0}
    current_numbers = {0}
    buttons = parse_line()

    while current_numbers:
        next_numbers = set()

        for button in buttons:
            for number in current_numbers:
                new_number = push_button(button, number)
                if len(str(new_number)) <= 4:
                    next_numbers.add(new_number)

        next_numbers -= final_numbers
        final_numbers.update(next_numbers)
        current_numbers = next_numbers

    print(sum(final_numbers))

part_one()
part_two()
