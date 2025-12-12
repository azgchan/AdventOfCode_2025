class Node:
    def __init__(self, id, connected = []):
        self.id = id
        self.connected = connected
    def __str__(self):
        return "Node " + str(self.id) + ' ' + str(self.connected)
    def __repr__(self):
        return "Node " + str(self.id) + ' ' + str(self.connected)

nodes = []
nodes.append(Node(0, [1,2]))
nodes.append(Node(1, [0,2]))
nodes.append(Node(2, [0,1,3]))
nodes.append(Node(3, [2]))

def traverseCircuit(nodes, node, circuitSoFar):
    print(str(node) + ' ' + str(circuitSoFar))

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

print(traverseCircuit(nodes, nodes[0], {}))