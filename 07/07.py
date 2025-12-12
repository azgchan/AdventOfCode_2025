import time

startTime = time.time()

# Ingest input
with open("07/07_sample.txt") as f:
# with open("07/07_input.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

# Part 1

# Array representing indices of previous row that have beams
currentBeamIndices = [False] * len(lines[0])
splitCount = 0

for line in lines:
    # Iterate through each cell in the row.
    # If the cell is '.', propagate whatever was before (don't do anything to the array)
    # If the cell is '^', check if we have a beam above
    #   If yes, make the cells left and right of this cell into beams (unless they are also '^')

    for cellIndex in range(len(line)):
        if line[cellIndex] == 'S':
            currentBeamIndices[cellIndex] = True
        elif line[cellIndex] == '^':
            isSplitting = currentBeamIndices[cellIndex]
            currentBeamIndices[cellIndex] = False
            if cellIndex != 0:
                if line[cellIndex-1] != '^':
                    currentBeamIndices[cellIndex-1] = isSplitting or currentBeamIndices[cellIndex-1]
            if cellIndex != len(line):
                if line[cellIndex+1] != '^':
                    currentBeamIndices[cellIndex+1] = isSplitting or currentBeamIndices[cellIndex+1]
            splitCount += 1 if isSplitting else 0
    
    # outputString = ""
    # for cellIndex in range(len(line)):
    #     if currentBeamIndices[cellIndex]:
    #         outputString += '|'
    #     else:
    #         outputString += line[cellIndex]
    
    # print(outputString)

print(splitCount)

# Part 2

# Array representing indices of previous row that have beams
currentBeamIndices = [False] * len(lines[0])
timelineCount = 0
splitCount = 0

for line in lines:
    # Iterate through each cell in the row.
    # If the cell is '.', propagate whatever was before (don't do anything to the array)
    # If the cell is '^', check if we have a beam above
    #   If yes, make the cells left and right of this cell into beams (unless they are also '^')

    currentBeamline = currentBeamIndices.copy()
    for cellIndex in range(len(line)):
        if line[cellIndex] == 'S':
            currentBeamline[cellIndex] = True
        elif line[cellIndex] == '^':
            isSplitting = currentBeamIndices[cellIndex]
            currentBeamline[cellIndex] = False
            if cellIndex != 0:
                if line[cellIndex-1] != '^':
                    # We add a new timeline if there is not already a beam to the left and the beam was split
                    if isSplitting and not currentBeamIndices[cellIndex-1]:
                        timelineCount += 1
                    currentBeamline[cellIndex-1] = isSplitting or currentBeamIndices[cellIndex-1]
            if cellIndex != len(line):
                if line[cellIndex+1] != '^':
                    # We add a new timeline if there is not already a beam to the right and the beam was split
                    if isSplitting and not currentBeamIndices[cellIndex+1]:
                        timelineCount += 1
                    currentBeamline[cellIndex+1] = isSplitting or currentBeamIndices[cellIndex+1]
            splitCount += 1 if isSplitting else 0
    currentBeamIndices = currentBeamline
    print(''.join(list(map(lambda x: '|' if x else '.', currentBeamline))))

print(str(splitCount) + " " + str(timelineCount))

endTime = time.time()

# Output to file
# with open("07/07_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")