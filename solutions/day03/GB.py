import sys

path = sys.argv[1] if len(sys.argv) > 1 else "/Users/gbrach/Downloads/day03_input.tsv"
with open(path) as f:
    grid = [line.rstrip("\n\r") for line in f if line.strip()]

trees = {(row, col) for row, line in enumerate(grid) for col, char in enumerate(line) if char == "#"}

count = 0
for row, line in enumerate(grid):
    tree_cols = [col for col, char in enumerate(line) if char == "#"]
    for i, left_col in enumerate(tree_cols):
        for right_col in tree_cols[i + 1:]:
            side = right_col - left_col
            bot_row = row + side
            if (bot_row, left_col) in trees and (bot_row, right_col) in trees:
                count += 1

print(count)


tree_list = sorted(trees)
count2 = 0
for i, (row1, col1) in enumerate(tree_list):
    for row2, col2 in tree_list[i + 1:]:
        shift_row, shift_col = -(col2 - col1), row2 - row1
        if (row1 + shift_row, col1 + shift_col) in trees and (row2 + shift_row, col2 + shift_col) in trees:
            count2 += 1
        if (row1 - shift_row, col1 - shift_col) in trees and (row2 - shift_row, col2 - shift_col) in trees:
            count2 += 1

print(count2 // 4)
