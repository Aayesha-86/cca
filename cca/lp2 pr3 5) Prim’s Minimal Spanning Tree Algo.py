import sys

# Number of vertices
V = 5


def printMST(parent, graph):
    print("Edge \tWeight")

    for i in range(1, V):
        print(parent[i], "-", i, "\t", graph[i][parent[i]])


def minKey(key, mstSet):
    minimum = sys.maxsize
    min_index = -1

    for v in range(V):
        if key[v] < minimum and mstSet[v] == False:
            minimum = key[v]
            min_index = v

    return min_index


def primMST(graph):

    key = [sys.maxsize] * V
    parent = [None] * V

    key[0] = 0
    mstSet = [False] * V

    parent[0] = -1

    for _ in range(V):

        u = minKey(key, mstSet)
        mstSet[u] = True

        for v in range(V):

            if (graph[u][v] > 0 and
                    mstSet[v] == False and
                    key[v] > graph[u][v]):

                key[v] = graph[u][v]
                parent[v] = u

    printMST(parent, graph)


# Graph represented as adjacency matrix
graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

# Driver Code
primMST(graph)