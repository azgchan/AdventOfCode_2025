import time
import math

startTime = time.time()

# Ingest input
# with open("08/08_sample.txt") as f:
with open("08/08_input.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

# Preprocessing: read all nodes in and create list of all possible pairs

pairs = []

for i in range(len(lines)):
    for j in range(i + 1, len(lines)):
        if j >= len(lines):
            continue
        coords1 = list(map(lambda x: int(x), lines[i].split(',')))
        coords2 = list(map(lambda x: int(x), lines[j].split(',')))
        distance = math.dist(coords1, coords2)

        pairVal = (i, j, distance)
        # print(pairVal)
        pairs.append(pairVal)

# Part 1

# Sort pairs by distance
pairs.sort(key=lambda x: x[2])
# print(list(map(lambda x: (x[0], x[1]), pairs)))
circuits = []

class Node:
    def __init__(self, id):
        self.id = id
        self.connected = []
    def __str__(self):
        return "Node " + str(self.id) + ' ' + str(self.connected)
    def __repr__(self):
        return "Node " + str(self.id) + ' ' + str(self.connected)

nodes = [Node(i) for i in range(len(lines))]

def connect(allNodes, node1, node2):
    if node1 not in allNodes[node2].connected:
        allNodes[node2].connected.append(node1)
    if node2 not in allNodes[node1].connected:
        allNodes[node1].connected.append(node2)
    return allNodes

initialConnections = 1000

for i in range(initialConnections):
    # Connect the first 1000 pairs (or 10 for sample) (since they're sorted by distance)
    nodes = connect(nodes, pairs[i][0], pairs[i][1])

# print(nodes)

# Keep track of nodes that haven't been traversed yet
remainingNodes = range(len(lines))
remainingNodes = set(remainingNodes)

def traverseCircuit(nodes, node, circuitSoFar):
    # print(str(node) + ' ' + str(circuitSoFar))

    if node.id in circuitSoFar:
        return {}
    
    circuit = {node.id}.union(circuitSoFar)
    for connectedNode in node.connected:
        if connectedNode in circuit:
            continue
        connectedNode = nodes[connectedNode]
        result = traverseCircuit(nodes, connectedNode, circuit)
        circuit = circuit.union(result)
    return circuit

# print(traverseCircuit(nodes, nodes[0], {}))

while len(remainingNodes) > 0:
    # print(remainingNodes)

    # Traverse the next available circuit
    nextCircuit = traverseCircuit(nodes, nodes[list(remainingNodes)[0]], {})
    circuits.append(nextCircuit)

    # Remove ids in circuit from remaining
    remainingNodes -= nextCircuit


# Sort circuits by size and multiply top 3 entries
circuits.sort(key=lambda x: len(x), reverse=True)
# print(circuits)
print(len(circuits[0])*len(circuits[1])*len(circuits[2]))

# Part 2

# Connect nodes until the length of the first circuit is the size of the input
allConnected = False
connectCount = initialConnections
lastLen = 0
while not allConnected:
    nodes = connect(nodes, pairs[connectCount][0], pairs[connectCount][1])
    # Traverse the first circuit and check its length
    circuit = traverseCircuit(nodes, nodes[0], {})
    # if (len(circuit) != lastLen):
    #     print(len(circuit))
    #     lastLen = len(circuit)
    if len(circuit) == len(nodes):
        allConnected = True
        break

    connectCount += 1

# print(pairs[connectCount])

# Multiply the x coordinates of the two nodes connected in the last connection
xcoord1 = lines[pairs[connectCount][0]].split(',')[0]
xcoord2 = lines[pairs[connectCount][1]].split(',')[0]
print(int(xcoord1) * int(xcoord2))

endTime = time.time()

# Output to file
# with open("08/08_output.txt", "w") as f:
#     f.write("")

print("Execution time:", endTime - startTime, "seconds")