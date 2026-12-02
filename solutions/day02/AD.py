import sys

#import file
inputfile = sys.argv[1]
#inputfile = "/Users/duboisa/Documents/advent_of_code_2026/day02/day2.txt"
with open(inputfile, "r") as f:
    program = list(f.read().strip()) # read file and put each letter on a new line and return as list
    #print(program)

colors = 'roygbv' # create the path of 6 letters
all_steps = [] # to check the first step
position = 0 # start at the first letter r in colors
total_steps = 0 
for instruction in program: # instruction = loop letters in the program 
    steps =0
    position += 1
    steps += 1
    # loop back to the beginning of colors position % len(colors)
    # != instructionkeep moving until the letter in colors is equal to the instruction
    while colors[position % len(colors)] != instruction:
        position += 1
        steps += 1
    total_steps += steps # sum the steps to get distance
    all_steps.append(steps) # to check the first step
#print(all_steps[:10]) # print to check the first 10 steps
print(f"d total distance: {total_steps}") # result

# part 2
# rearrange program to get the highest distance
position = 0
total_steps = 0
new_program = []
while program:
    best_instruction = None
    best_distance = -1
    for instruction in set(program): # check available lettes set() gives unique letters still available in program
        target = colors.index(instruction)
        # calulate the distance to the target letter, wrapping around if necessary
        distance = (target - position) % len(colors)
        if distance == 0:
            distance = len(colors)
        # keep the letter with the highest distance
        if distance > best_distance:
            best_distance = distance
            best_instruction = instruction
    # Move to the selected letter
    position = colors.index(best_instruction)
    # Update total distance
    total_steps += best_distance
    # Save the selected instruction
    new_program.append(best_instruction)
    # Remove only one occurrence of that letter
    program.remove(best_instruction)
#print("New program:", ''.join(new_program))
print("Distance rearranged program:", total_steps) # results 2


