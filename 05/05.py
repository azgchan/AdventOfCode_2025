import time

startTime = time.time()

# Ingest input
# with open("05/05_sample.txt") as f:
with open("05/05_input.txt") as f:
    lines = f.readlines()

ranges = []
ingredientIDs = []

rangesDone = False

for line in lines:
    line = line.strip()
    if line == "":
        rangesDone = True
        continue

    if not rangesDone:
        values = line.split('-')
        ranges.append((int(values[0]), int(values[1])))
    else:
        ingredientIDs.append(int(line))

# Part 1

def isValidID(rangeArray, id):
    for rangeVal in rangeArray:
        if id >= rangeVal[0] and id <= rangeVal[1]:
            return True
    return False

validCount = 0
for id in ingredientIDs:
    if isValidID(ranges, id):
        validCount += 1
print(validCount)

# Part 2

# Merge ranges
# Sort ranges by lower bound
# Then, iterate through until second last key
# If lower bound of next range is less than or lines up with upper bound of current range, merge

ranges = sorted(ranges, key=lambda x: x[0])
index = 0
while index < len(ranges) - 1:
    if ranges[index][1] + 1 >= ranges[index+1][0]:
        ranges[index] = (ranges[index][0], max(ranges[index][1], ranges[index+1][1]))
        del ranges[index+1]
    else:
        index += 1

# Now, just take difference of upper and lower bounds of each range, then sum
totalID = 0
for rangeVal in ranges:
    totalID += rangeVal[1] - rangeVal[0] + 1

print(ranges)
print(totalID)

endTime = time.time()

# Output to file
# with open("05/05_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")