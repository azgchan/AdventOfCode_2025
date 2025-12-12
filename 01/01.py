import time

startTime = time.time()

with open('01/01_input.txt', 'r') as input:
    inputString = input.readlines()

### Part 1

currentPos = 50
zeroCount = 0
for line in inputString:
    line = line.strip()
    # If the line starts with R, add the number, else subtract it
    if line[0] == 'R':
        currentPos += int(line[1:])
    elif line[0] == 'L':
        currentPos -= int(line[1:])
    # Keep track of how many times we hit position 0 (when currentPos mod 100 is 0)
    if currentPos % 100 == 0:
        zeroCount += 1

print("Times landed at zero: " + str(zeroCount))

### Part 2

## counts extra left from zero crossings

currentPos = 50
zeroCount = 0
output = ""
for line in inputString:
    line = line.strip()
    turnValue = int(line[1:])
    # Check how many times turnValue crosses a multiple of 100
    zeroCount += turnValue // 100
    turnValue = turnValue % 100
    # If the line starts with L, subtract the turnValue
    if line[0] == 'L':
        turnValue = -turnValue
        # If we are at zero and turn value is negative, don't count the extra zero crossing
        if currentPos == 0 and turnValue < 0:
            zeroCount -= 1
    currentPos += turnValue
    # If we are greater than 100 or less than 0, wrap around and add one more to zeroCount
    if currentPos >= 100 or currentPos <= 0:
        zeroCount += 1
        currentPos = currentPos % 100

    # output += "move:" + line + " current pos:" + str(currentPos) + " zero count:" + str(zeroCount) + "\n"

# with open('01_output.txt', 'w') as outputFile:
#     outputFile.write(output)

endTime = time.time()

print("Times crossed and landed at zero: " + str(zeroCount))
print("Execution time:", endTime - startTime, "seconds")