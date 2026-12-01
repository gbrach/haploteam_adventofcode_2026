import sys

numbers = []

#import file
file = sys.argv[1]
#file = "/Users/duboisa/Documents/advent_of_code_2026/day1/day1.txt"
with open(file, "r") as f:
    for line in f:
        numbers.append(int(line.strip()))

# count occurrences of each number
counts = {}
for number in numbers:
    if number in counts:
        counts[number] += 1
    else:
        counts[number] = 1
#print(counts)

# look for 3 most common and 3 least common numbers
most_common = []
for i in range(3):
    max_number = None
    max_count = 0
    for number, count in counts.items():
        if count > max_count and number not in most_common:
            max_number = number
            max_count = count
    most_common.append(max_number)
#print(most_common)

least_common = []
for i in range(3):
    min_number = None
    min_count = float('inf') # positive infinity
    for number, count in counts.items():
        if count < min_count and number not in least_common:
            min_number = number
            min_count = count
    least_common.append(min_number)
#print(least_common)

# multiply most/least common numbers together
result = 1
for number in most_common:
    result *= number
print(result)

# multiply most/least common numbers together
result = 1
for number in least_common:
    result *= number
print(result)
