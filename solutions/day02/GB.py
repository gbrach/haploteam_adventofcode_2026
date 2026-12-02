import sys
from collections import Counter

input_file = sys.argv[1] if len(sys.argv) > 1 else "inputs/day02_input.tsv" 


def solve():
    with open(input_file, "r") as f:
        program = f.read().strip()

    waypoints = "roygbv"

    dist = {(a, b): (j - i - 1) % 6 + 1 for i, a in enumerate(waypoints) for j, b in enumerate(waypoints)}
    part1 = sum(dist[pair] for pair in zip("r" + program, program))

    counts = Counter(program)
    pos = 0
    part2 = 0

    while any(counts.values()):
        for d in range(6, 0, -1):
            target_idx = (pos + d) % 6
            target_char = waypoints[target_idx]

            if counts[target_char] > 0:
                n = counts[target_char]
                part2 += d + (n - 1) * 6
                counts[target_char] = 0
                pos = target_idx
                break

    print(part1)
    print(part2)

solve()