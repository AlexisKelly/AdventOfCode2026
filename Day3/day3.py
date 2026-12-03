from itertools import combinations

def count_squares(text):
    grid = [line.strip() for line in text.splitlines() if line.strip()]
    height = len(grid)
    count = 0

    for y, row in enumerate(grid):
        tree_columns = [x for x, cell in enumerate(row) if cell == "#"]

        # Choose two trees as the top corners.
        for i, left in enumerate(tree_columns):
            for right in tree_columns[i + 1:]:
                side = right - left
                bottom_y = y + side

                # Check the two bottom corners.
                if (bottom_y < height
                    and grid[bottom_y][left] == "#"
                    and grid[bottom_y][right] == "#"):
                    count += 1

    return count

def count_squares_part2(text):
    trees = {
        (x, y)
        for y, line in enumerate(text.splitlines())
        for x, cell in enumerate(line.strip())
        if cell == "#"
    }

    count = 0

    for p1, p2 in combinations(trees, 2):
        # Give the edge a consistent left-to-right direction.
        if p1[0] > p2[0]:
            p1, p2 = p2, p1

        x1, y1 = p1
        x2, y2 = p2
        dx = x2 - x1
        dy = y2 - y1

        # Use edges pointing right and level/down.
        if dx == 0 or dy < 0:
            continue

        # Rotate the edge 90° clockwise to find the other corners.
        corner3 = (x1 - dy, y1 + dx)
        corner4 = (x2 - dy, y2 + dx)

        if corner3 in trees and corner4 in trees:
            count += 1

    return count

day3_Input = open("input.txt", "r")
print("Part 1:", count_squares(day3_Input.read()))
day3_Input_part2 = open("input.txt", "r")
print("Part 2:", count_squares_part2(day3_Input_part2.read()))