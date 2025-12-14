import time

startTime = time.time()

# Ingest input
with open("10/10_sample.txt") as f:
# with open("10/10_input.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

# Ingest input
lights = []
buttons = []
joltages = []

for line in lines:
    elements = line.split(' ')
    buttonArray = []
    for element in elements:
        if element[0] == '[':
            element = list(element[1:-1])
            for charIndex in range(len(element)):
                element[charIndex] = '0' if element[charIndex] == '.' else '1'
            lights.append(element)
        elif element[0] == '(':
            element = element[1:-1]
            element = element.split(',')
            element = list(map(lambda x: int(x), element))
            buttonArray.append(element)
        else:
            element = element[1:-1]
            element = element.split(',')
            element = list(map(lambda x: int(x), element))
            joltages.append(element)
    buttons.append(buttonArray)

# print(lights)
# print(buttons)
# print(joltages)

# Part 1
# Buttons are equivalent to XOR
# For a button e.g. [1, 3], this can be represented as [0, 1, 0, 1] (depending on total number of indicator lights)

# Build tree
# - each node is a possible light configuration
# - nodes are connected by the buttons it takes to get there
# - final goal is to find shortest path between [....] and target light config (e.g. [.##.])

# Implement tree as dictionary where each entry [i] is the base 10 representation of lights converted to binary
# e.g. [.##.] = 0110 = 6
# each node contains a list of all connected nodes

configTree = {0: []}


# Part 2


endTime = time.time()

# Output to file
# with open("10/10_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")