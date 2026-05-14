import sys

# Number of vertices
V = 5


def minDistance(dist, visited):
    minimum = sys.maxsize
    min_index = -1

    for v in range(V):
        if dist[v] < minimum and visited[v] == False:
            minimum = dist[v]
            min_index = v

    return min_index


def dijkstra(graph, src):

    dist = [sys.maxsize] * V
    dist[src] = 0
    visited = [False] * V

    for _ in range(V):

        u = minDistance(dist, visited)
        visited[u] = True

        for v in range(V):

            if (graph[u][v] > 0 and
                    visited[v] == False and
                    dist[v] > dist[u] + graph[u][v]):

                dist[v] = dist[u] + graph[u][v]

    print("Vertex \t Distance from Source")

    for node in range(V):
        print(node, "\t\t", dist[node])


# Graph represented as adjacency matrix
graph = [
    [0, 10, 0, 5, 0],
    [10, 0, 1, 2, 0],
    [0, 1, 0, 0, 4],
    [5, 2, 0, 0, 2],
    [0, 0, 4, 2, 0]
]

# Driver Code
dijkstra(graph, 0)