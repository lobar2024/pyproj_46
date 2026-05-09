import heapq

def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    prev = {node: None for node in graph}
    heap = [(0, start)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: continue
        for v, w in graph[u].items():
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev

def shortest_path(prev, start, end):
    path, cur = [], end
    while cur:
        path.append(cur)
        cur = prev[cur]
    return path[::-1] if path[-1] == start else []

if __name__ == "__main__":
    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"D": 3, "C": 1},
        "C": {"B": 1, "D": 5},
        "D": {}
    }
    dist, prev = dijkstra(graph, "A")
    print("Masofalar:", dist)
    print("A → D yo'l:", shortest_path(prev, "A", "D"))
