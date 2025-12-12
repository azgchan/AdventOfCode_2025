import time

startTime = time.time()

# Ingest input
# with open("06/06_sample.txt") as f:
with open("06/06_input.txt") as f:
    lines = f.readlines()

# Part 1
# Iterate through input by column and create new array of answers

inputGrid = []

# Preprocess input by creating 2D array of input
for line in lines:
    line = line.strip()
    inputLine = line.split(' ')
    # Filter out elements that are the empty string (added when there are multiple spaces in line)
    inputGrid.append(list(filter(('').__ne__, inputLine)))

# print(inputGrid)

totalValue = 0

for col in range(len(inputGrid[0])):
    addOperation = inputGrid[-1][col] == '+'
    columnTotal = 0 if addOperation else 1
    for row in range(len(inputGrid)-1):
        currVal = int(inputGrid[row][col])
        if addOperation:
            columnTotal += currVal
        else:
            columnTotal *= currVal
    totalValue += columnTotal

print(totalValue)

# Part 2
# New way to preprocess input: iterate through all rows at once, creating new number when all values show as ' '

inputNumbers = [[]]
operations = []

currentInputNumber = 0

# We iterate one less time because of the newline character contributing to length of line
for col in range(len(lines[0]) - 1):
    # Each index is an entire number (take the whole column)
    number = ''
    for row in lines:
        row.removesuffix('\n')
        if row[col] == ' ':
            continue
        elif row[col] == '*':
            operations.append(False)
        elif row[col] == '+':
            operations.append(True)
        else:
            number += row[col]
    # If number is empty string, move on to next array in inputGrid
    if number == '':
        currentInputNumber += 1
        inputNumbers.append([])
    else:
        inputNumbers[currentInputNumber].append(int(number))

totalValue = 0

for i in range(len(inputNumbers)):
    problemTotal = 0 if operations[i] else 1
    for num in inputNumbers[i]:
        if operations[i]:
            problemTotal += num
        else:
            problemTotal *= num
    totalValue += problemTotal

print(totalValue)

endTime = time.time()

# Output to file
# with open("06/06_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")