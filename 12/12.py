import time

startTime = time.time()

# Ingest input
with open("12/12_sample.txt") as f:
# with open("12/12_input.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]


# Part 1

# Part 2


endTime = time.time()

# Output to file
# with open("12/12_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")