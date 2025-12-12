import time

startTime = time.time()

# Ingest input
# with open("03/03_sample.txt") as f:
with open("03/03_input.txt") as f:
    lines = f.readlines()

def findLargestDigit(numString, numDigitsToExclude):
    largestSoFar = -1
    largestIndex = 0
    stringLength = len(numString)
    for index in range(stringLength - numDigitsToExclude):
        digit = int(numString[index])
        if digit > largestSoFar:
            largestSoFar = digit
            largestIndex = index
    return [largestSoFar, largestIndex]

# Part 1

largestNumbersPerLine = []

for line in lines:
    line = line.strip()
    # Find the largest digit excluding the last digit of the line,
    # then the largest digit starting from the index of the largest
    digitOne = findLargestDigit(line, 1)
    digitTwo = findLargestDigit(line[digitOne[1]+1:], 0)
    largestNumbersPerLine.append(int(str(digitOne[0])+str(digitTwo[0])))

# print(largestNumbersPerLine)
print(sum(largestNumbersPerLine))

# Part 2
# Same algo as part 1 but generalized
# For n batteries, iterate n times
# Each iteration i, Find the largest digit excluding the last n-i digits
# Then, start from the index of the last digit

largestNumbersPerLine = []

for line in lines:
    digits = []
    line = line.strip()
    numDigits = 11
    while numDigits >= 0:
        nextDigit = findLargestDigit(line, numDigits)
        line = line[nextDigit[1]+1:]
        digits.append(str(nextDigit[0]))
        numDigits -= 1
    largestNumbersPerLine.append(int("".join(digits)))

print(largestNumbersPerLine)
print(sum(largestNumbersPerLine))

endTime = time.time()

# Output to file
# with open("03/03_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")