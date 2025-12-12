import time

startTime = time.time()

# Ingest input
# with open("02/02_sample.txt") as f:
with open("02/02_input.txt") as f:
    line = f.read().strip()
ranges = line.split(",")

# Part 1

# Naive solution: check each number in each range
def isValidRange(rangeLower, rangeUpper):
    validNumbers = []
    for n in range(rangeLower, rangeUpper + 1):
        if isValid(str(n)):
            validNumbers.append(n)
    return validNumbers

def isValid(numString):
    if len(numString) % 2 == 1:
        return False
    half = len(numString) / 2
    for i in range(int(half)):
        if numString[i] != numString[i + int(half)]:
            return False
    return True

allValidNumbers = []
for r in ranges:
    rangeLower, rangeUpper = map(int, r.split("-"))
    validNumbers = isValidRange(rangeLower, rangeUpper)
    allValidNumbers.extend(validNumbers)

# print("All valid numbers:", allValidNumbers)
print("Sum of all valid numbers:", sum(allValidNumbers))

# Part 2
# Naive solution: check each number in each range
# Check each length of sequence from len/2 to 1
# Reuse isValidRange from part 1 but redo isValid

def isValid(numString):
    sequenceLength = len(numString)//2
    while sequenceLength >= 1:
        match = True
        if len(numString) % sequenceLength != 0:
            sequenceLength -= 1
            continue
        sequenceCopies = len(numString) // sequenceLength
        for digitIndex in range(sequenceLength):
            digit = numString[digitIndex]
            for sequenceCopyIndex in range(sequenceCopies):
                compareDigit = numString[sequenceLength*sequenceCopyIndex + digitIndex]
                if digit != compareDigit:
                    match = False
                    break
            if not match:
                break
        if match:
            return True
        sequenceLength -= 1
    return False

allValidNumbers = []
for r in ranges:
    rangeLower, rangeUpper = map(int, r.split("-"))
    validNumbers = isValidRange(rangeLower, rangeUpper)
    allValidNumbers.extend(validNumbers)

endTime = time.time()
# print("All new valid numbers:", allValidNumbers)
print("Sum of all new valid numbers:", sum(allValidNumbers))

# Output valid numbers to file
with open("02/02_output.txt", "w") as f:
    for number in allValidNumbers:
        f.write(str(number) + "\n")

print("Execution time:", endTime - startTime, "seconds")