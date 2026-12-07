with open('input.txt', 'r') as inputFile:
    forest = [list(line.strip()) for line in inputFile]

height = len(forest)
width = len(forest[0])

def count_squares(x, y):
    total = 0
    if forest[y][x] == '.':
        return total
    else:
        for i in range(1, min(height - y, width - x)):
            if forest[y + i][x] == '.' or forest[y][x + i] == '.' or forest[y + i][x + i] == '.':
                continue
            total += 1
    return total

def count_rotated_squares(x, y):
    total = 0
    if forest[y][x] == '.':
        return total
    else:
        #print(f"Checking rotated squares from ({x}, {y})")
        for i in range(1, min(width, height)):
            #print(f"Checking size {i} rotated square")
            for j in range(0, i):
                x_diff = i - j
                y_diff = j
                #print(f"Diffs: x_diff={x_diff}, y_diff={y_diff}")
                #print(f"Checking points: ({x + x_diff}, {y + y_diff}), ({x + x_diff - y_diff}, {y + y_diff + x_diff}), ({x - y_diff}, {y + x_diff})")
                if (y + y_diff >= height or x + x_diff >= width or
                    y + y_diff + x_diff >= height or x + x_diff - y_diff >= width or
                    y + x_diff >= height or x - y_diff < 0):
                    #print("Out of bounds, skipping")
                    continue
                if (forest[y + y_diff][x + x_diff] == '.' or
                    forest[y + y_diff + x_diff][x + x_diff - y_diff] == '.' or
                    forest[y + x_diff][x - y_diff] == '.'):
                    #print("Found '.', skipping")
                    continue
                #print("Gucci")
                total += 1
    return total

def part_one():
    total = 0
    
    for y in range(height - 1):
        for x in range(width - 1):
            total += count_squares(x, y)

    print(total)

def part_two():
    total = 0
    for y in range(height - 1):
        for x in range(width - 1):
            total += count_rotated_squares(x, y)
    print(total)

part_one()
part_two()
