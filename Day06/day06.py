with open('input.txt', 'r') as inputFile:
    lines = [line.strip() for line in inputFile]

def part_one():
    edges = {}
    for line in lines:
        a, b = line.split("-")
        b = b.split(",")
        for node in b:
            edges.setdefault(node, []).append(a)
            edges.setdefault(a, []).append(node)
    sorted_edges = sorted(edges.items(), key=lambda x: len(x[1]), reverse=False)
    # the sorted edges have either 2 edges (corner) or 3 edges (side) or 4 edges (center)
    # split into three lists based on the number of edges
    corners = [edge for edge in sorted_edges if len(edge[1]) == 2]
    sides = [edge for edge in sorted_edges if len(edge[1]) == 3]
    centers = [edge for edge in sorted_edges if len(edge[1]) == 4]
    print(sorted_edges)
    print(f"Corners: {corners}")
    print(f"Sides: {sides}")
    print(f"Centers: {centers}")

    num_nodes = len(edges)
    print(f"Number of nodes: {num_nodes}")

    # create a grid that fits the number of nodes
    grid_size = int(num_nodes ** 0.5)
    grid = [["." for _ in range(grid_size)] for _ in range(grid_size)]

    # start with first corner
    grid[0][0] = corners[0][0]
    corners.remove(corners[0])

    # go down first column
    for i in range(1, grid_size):
        for side in sides:
            if grid[i - 1][0] in side[1]:
                grid[i][0] = side[0]
                sides.remove(side)
                break

    #print(f"Grid after filling first column: {grid}")
    
    for corner in corners:
        if grid[grid_size - 2][0] in corner[1]:
            grid[grid_size - 1][0] = corner[0]
            corners.remove(corner)
            print(f"added corner {corner[0]} to bottom left")
            break

    #print(f"Grid after filling first column with corners: {grid}")
    
    # Go across last row
    for i in range(1, grid_size):
        for side in sides:
            if grid[grid_size - 1][i - 1] in side[1]:
                grid[grid_size - 1][i] = side[0]
                sides.remove(side)
                break

    #print(f"Grid after filling last row: {grid}")
    
    for corner in corners:
        if grid[grid_size - 1][grid_size - 2] in corner[1]:
            grid[grid_size - 1][grid_size - 1] = corner[0]
            corners.remove(corner)
            print(f"added corner {corner[0]} to bottom right")
            break

    ##print(f"Grid after filling last row with corners: {grid}")

    # Go up last column
    for i in range(grid_size - 2, 0, -1):
        for side in sides:
            if grid[i + 1][grid_size - 1] in side[1]:
                grid[i][grid_size - 1] = side[0]
                sides.remove(side)
                break

    #print(f"Grid after filling last column: {grid}")

    for corner in corners:
        if grid[1][grid_size - 1] in corner[1]:
            grid[0][grid_size - 1] = corner[0]
            corners.remove(corner)
            print(f"added corner {corner[0]} to top right")
            break

    #print(f"Grid after filling last column with corners: {grid}")

    # Go back across first row
    for i in range(grid_size - 2, 0, -1):
        for side in sides:
            if grid[0][i + 1] in side[1]:
                grid[0][i] = side[0]
                sides.remove(side)
                break

    # Go from left to right, top to bottom of all the center pieces, 
    # and fill in the grid with the center pieces, 
    for i in range(1, grid_size - 1):
        for j in range(1, grid_size - 1):
            for center in centers:
                if grid[i - 1][j] in center[1] and grid[i][j - 1] in center[1]:
                    grid[i][j] = center[0]
                    centers.remove(center)
                    break

    print(f"Grid: {grid}")

    # Find the center of the grid and print the center
    center = grid[grid_size // 2][grid_size // 2]
    print(f"Center: {center}")

    # For part 2: Find the coordinates of the four points we need
    for i in range(grid_size):
        for j in range(grid_size):
            if grid[i][j] == '1':
                print(f"Found 1 at position ({j}, {i})")
                break
            elif grid[i][j] == '2':
                print(f"Found 2 at position ({j}, {i})")
                break
            elif grid[i][j] == '3':
                print(f"Found 3 at position ({j}, {i})")
                break
            elif grid[i][j] == '2026':
                print(f"Found 2026 at position ({j}, {i})")
                break

    
"""
Offline, I found all the distances between the original points.
Then solved the system of equation on the second set of points using the distances
        x	y
1	    31	7
2	    21	26
3	    4	31
2026	13	36
		
	    x	y
1	    47	30
2	    29	59
3	    56	35
2026	39	40   <- Solved for this
"""

def part_two():
    pass

part_one()
part_two()
