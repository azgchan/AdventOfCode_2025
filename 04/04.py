import time

startTime = time.time()

# Ingest input
# with open("04/04_sample.txt") as f:
with open("04/04_input.txt") as f:
    inputGrid = f.readlines()

for i in range(len(inputGrid)):
    inputGrid[i] = inputGrid[i].strip()

# print(inputGrid)

# Part 1
# Iterate through grid
# If spot is @, count adjacent
# Edge cases are corners and edges

def checkCell(grid, row, col):
    rollLimit = 4
    currentRollCount = 0

    width = len(grid[0])
    height = len(grid)

    # We add an extra because range(x,y) is not inclusive
    rowRange = (row - 1, row + 2)
    colRange = (col - 1, col + 2)

    for curRow in range(rowRange[0], rowRange[1]):
        if curRow < 0 or curRow >= height:
            continue
        for curCol in range(colRange[0], colRange[1]):
            if curCol < 0 or curCol >= width:
                continue
            # If current cell, skip counting
            if curRow == row and curCol == col:
                continue
            if grid[curRow][curCol] == '@':
                currentRollCount += 1
    
    return currentRollCount < rollLimit
            
width = len(inputGrid[0])
height = len(inputGrid)

validCells = []
rollCount = 0

for row in range(height):
    for col in range(width):
        if (inputGrid[row][col]) != '@':
            continue
        if checkCell(inputGrid, row, col):
            rollCount += 1
            validCells.append((row, col))

# print(validCells)
print(rollCount)

# Part 2
# Iterate through grid, turning valid cells into '.'
# Repeat until rollCount comes up as 0

def processGrid(grid):
    rollCount = 0
    for row in range(height):
        for col in range(width):
            if (grid[row][col]) != '@':
                continue
            # If valid cell, remove @ and add to rollCount
            if checkCell(grid, row, col):
                rollCount += 1
                grid[row] = grid[row][:col] + '.' + grid[row][col+1:]
    return grid, rollCount

rollTotal = 0

while rollCount > 0:
    grid, rollCount = processGrid(inputGrid)
    rollTotal += rollCount

print(rollTotal)

endTime = time.time()

# Output to file
# with open("04/04_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")