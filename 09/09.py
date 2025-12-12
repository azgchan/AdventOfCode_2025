import time
import math

startTime = time.time()

# Ingest input
# with open("09/09_sample.txt") as f:
with open("09/09_input.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

tiles = list(map(lambda x: list(map(lambda y: int(y), x.split(','))), lines))
# print(tiles)

# Part 1

def area(tile1, tile2):
    return (abs(tile2[0] - tile1[0]) + 1) * (abs(tile2[1] - tile1[1]) + 1)

largestSoFar = 0
for i in range(len(tiles)):
    for j in range(i, len(tiles)):
        largestSoFar = max(largestSoFar, area(tiles[i], tiles[j]))
    
print(largestSoFar)

# Part 2


endTime = time.time()

# Output to file
# with open("09/09_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")