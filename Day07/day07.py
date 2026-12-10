with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def get_location(points, node):
    description = points[node]

    if "is at" in description:
        return description.rsplit(" ", 1)[-1]

    parts = description.split()
    if "is between" in description:
        return get_between_location(
            get_location(points, parts[2]),
            get_location(points, parts[4]),
        )

    if "from" in description:
        return get_point_from(parts[1], get_location(points, parts[3]))

    raise ValueError(f"Unknown location description for {node}: {description}")

def get_point_from(dist, pt):
    dx, dy = map(int, dist.split(','))
    ptx, pty = map(int, pt.split(','))
    return f"{ptx + dx},{pty + dy}"

def get_between_location(pt1, pt2):
    x1, y1 = map(int, pt1.split(','))
    x2, y2 = map(int, pt2.split(','))
    return f"{(x1 + x2) // 2},{(y1 + y2) // 2}"

def part_one():
    points = dict(line.split(" ", 1) for line in lines)

    loc = get_location(points, "SHOVEL")
    print(loc)

def part_two():
    points = {}
    for line in lines:
        p = line.split(" ", 1)
        points[p[0]] = p[1]
    #print(points)
    
    #loc = get_location(points, "X")
    #print(loc)

part_one()
part_two()
