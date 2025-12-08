# https://adventofcode.com/2025/day/4

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
roll_matrix = [list(row) for row in input_file.read_text().splitlines()]

h_limit = len(roll_matrix[0])
v_limit = len(roll_matrix)

roll_markers = ["@", "!"]  # rolls marked "!" are pending removal

total_roll_count = 0

while True:
    inner_roll_count = 0

    for row in range(h_limit):
        for col in range(v_limit):
            if roll_matrix[row][col] in roll_markers:
                adjacent_rolls = 0

                for h_adj in [row - 1, row, row + 1]:
                    for v_adj in [col - 1, col, col + 1]:
                        if (
                            0 <= h_adj < h_limit
                            and 0 <= v_adj < v_limit
                            and (h_adj, v_adj) != (row, col)
                        ):
                            if roll_matrix[h_adj][v_adj] in roll_markers:
                                adjacent_rolls += 1

                if adjacent_rolls < 4:
                    inner_roll_count += 1
                    total_roll_count += 1
                    roll_matrix[row][col] = "!"

    if inner_roll_count == 0:
        break

    for row in range(h_limit):
        while "!" in roll_matrix[row]:
            roll_matrix[row][roll_matrix[row].index("!")] = "."


print(total_roll_count)
