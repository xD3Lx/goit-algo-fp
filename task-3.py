import heapq
from math import inf


def dijkstra(graph, start):
    dist = {vert: inf for vert in graph}
    prev = {vert: None for vert in graph}
    dist[start] = 0
    visited = set()

    # heap entries are (current_best_distance, vertex)
    heap = [(0, start)]

    while heap:
        distance, min_vertex = heapq.heappop(heap)

        if min_vertex in visited:
            continue

        visited.add(min_vertex)

        for adjacent_vertex, weight in graph[min_vertex]:
            new_dist = distance + weight
            if new_dist < dist[adjacent_vertex]:
                dist[adjacent_vertex] = new_dist
                prev[adjacent_vertex] = min_vertex
                heapq.heappush(heap, (new_dist, adjacent_vertex))

    return dist, prev


def reconstruct_path(prev, target):
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return list(reversed(path))


adj_list = {
    "Kyiv":         [("Cherkasy", 190), ("Odesa", 480)],
    "Cherkasy":     [("Kyiv", 190), ("Odesa", 450), ("Kharkiv", 404)],
    "Odesa":        [("Cherkasy", 450), ("Kyiv", 480), ("Zaporizhzhia", 460)],
    "Kharkiv":      [("Cherkasy", 404), ("Dnipro", 217)],
    "Dnipro":       [("Kharkiv", 217), ("Zaporizhzhia", 85)],
    "Zaporizhzhia": [("Odesa", 460), ("Dnipro", 85)],
}

if __name__ == "__main__":
    for vert, neighbor in adj_list.items():
        connections = ", ".join(f"{n}({w})" for n, w in neighbor)
        print(f"{vert}: [{connections}]")

    print()

    start = "Kyiv"
    dist, prev = dijkstra(adj_list, start)

    print(f"Shortest paths from {start}:\n")
    print(f"{'Destination':<14} | {'Distance':>8} | Path")
    print("-" * 100)
    for v in adj_list:
        path = reconstruct_path(prev, v) if dist[v] != inf else []
        path_str = " -> ".join(path) if path else "(unreachable)"
        print(f"{v:<14} | {dist[v]:>8} | {path_str}")