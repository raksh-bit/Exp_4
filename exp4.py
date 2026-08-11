import heapq


def dijkstra(graph, source):
    """
    Dijkstra's Algorithm using Min-Heap
    Time: O((V + E) log V)
    Space: O(V)
    """

    n = len(graph)

    dist = [float('inf')] * n
    prev = [None] * n

    dist[source] = 0

    # (distance, vertex)
    pq = [(0, source)]

    visited = set()

    while pq:

        d, u = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)

        for v, w in graph[u]:

            if dist[u] + w < dist[v]:

                dist[v] = dist[u] + w
                prev[v] = u

                heapq.heappush(pq, (dist[v], v))

    return dist, prev


def reconstruct_path(prev, source, target):

    path = []
    node = target

    while node is not None:
        path.append(node)
        node = prev[node]

    path.reverse()

    if path[0] == source:
        return path

    return []


# ---------------------------------------------------------
# Graph Definition
# ---------------------------------------------------------

graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: [(4, 3)],
    4: [(5, 2)],
    5: []
}


# ---------------------------------------------------------
# Source Vertex
# ---------------------------------------------------------

source = 0

dist, prev = dijkstra(graph, source)


# ---------------------------------------------------------
# Display Output
# ---------------------------------------------------------

print(f"Shortest paths from vertex {source}:")
print(f"{'Vertex':>8}{'Distance':>12}{'Path':>35}")
print("-" * 60)

for v in range(len(graph)):

    path = reconstruct_path(prev, source, v)

    if path:
        path_str = " -> ".join(map(str, path))
    else:
        path_str = "No path"

    if dist[v] == float('inf'):
        distance = "INF"
    else:
        distance = str(dist[v])

    print(f"{v:>8}{distance:>12}{path_str:>35}")