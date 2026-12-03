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

day3_Input = open("input.txt", "r")
print(count_squares(day3_Input.read()))