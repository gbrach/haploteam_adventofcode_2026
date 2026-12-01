from collections import Counter
import sys

input_file = sys.argv[1] # "inputs/day01_input.tsv"
with open(input_file, 'r') as f:
    lines = f.readlines()

# collapse
ranked = Counter([int(line.strip()) for line in lines]).most_common()

print(ranked[:3][0][0] * ranked[:3][1][0] * ranked[:3][2][0])
print(ranked[-3:][0][0] * ranked[-3:][1][0] * ranked[-3:][2][0])