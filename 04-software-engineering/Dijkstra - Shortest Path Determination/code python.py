"""Shortest paths from a single source in a weighted undirected graph (Dijkstra).

Input file (graph.txt): one "u v weight" edge per line, optional "-1" terminator.
Run with --test to check the implementation against known distances.
"""
import heapq
import sys
from pathlib import Path

GRAPH_FILE = Path(__file__).with_name("graph.txt")


def read_graph(path):
    """Parse the edge list into {vertex: {neighbour: weight}}."""
    graph = {}
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            fields = line.split()
            if not fields:
                continue
            if fields[0] == "-1":
                break
            if len(fields) < 3:
                continue
            try:
                u, v, weight = (int(field) for field in fields[:3])
            except ValueError:
                continue  # tolerate header or comment lines
            graph.setdefault(u, {})[v] = weight
            graph.setdefault(v, {})[u] = weight
    return graph


def dijkstra(graph, start):
    """Return (distances, predecessors) for every vertex reachable from start."""
    distances = {vertex: float("inf") for vertex in graph}
    predecessors = {vertex: None for vertex in graph}
    distances[start] = 0

    queue = [(0, start)]
    while queue:
        distance, u = heapq.heappop(queue)
        if distance > distances[u]:
            continue  # stale heap entry, already relaxed
        for v, weight in graph[u].items():
            candidate = distance + weight
            if candidate < distances[v]:
                distances[v] = candidate
                predecessors[v] = u
                heapq.heappush(queue, (candidate, v))
    return distances, predecessors


def build_path(predecessors, start, end):
    """Walk the predecessor chain backwards; None when end is unreachable."""
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = predecessors.get(current)
    path.reverse()
    return path if path and path[0] == start else None


def path_cost(graph, path):
    """Total weight of a vertex chain, or None if an edge is missing."""
    total = 0
    for u, v in zip(path, path[1:]):
        if v not in graph.get(u, {}):
            return None
        total += graph[u][v]
    return total


def print_results(graph, start):
    distances, predecessors = dijkstra(graph, start)
    print(f"\nShortest paths from x_{start}")
    print("-" * 46)
    print("Vertex\t Distance\t Path")
    for vertex in sorted(graph):
        distance = distances[vertex]
        path = build_path(predecessors, start, vertex)
        chain = " -> ".join(f"x_{node}" for node in path) if path else "unreachable"
        shown = int(distance) if distance != float("inf") else "inf"
        print(f"x_{vertex}\t {shown}\t\t {chain}")


def self_test():
    """Same graph as graph.txt, with hand-checked distances and path costs."""
    edges = [
        (1, 2, 15), (1, 3, 5), (1, 7, 10), (2, 6, 2), (2, 5, 1),
        (2, 3, 4), (3, 5, 5), (3, 4, 4), (4, 5, 7), (5, 8, 1),
    ]
    graph = {}
    for u, v, weight in edges:
        graph.setdefault(u, {})[v] = weight
        graph.setdefault(v, {})[u] = weight

    expected = {1: 0, 2: 9, 3: 5, 4: 9, 5: 10, 6: 11, 7: 10, 8: 11}
    distances, predecessors = dijkstra(graph, 1)

    assert distances == expected, f"distances: got {distances}, want {expected}"

    # Every advertised path must really exist and cost what the table claims.
    for vertex, distance in distances.items():
        path = build_path(predecessors, 1, vertex)
        assert path is not None, f"no path to {vertex}"
        assert path_cost(graph, path) == distance, f"path to {vertex} costs {path_cost(graph, path)}, table says {distance}"

    # x_8 is reachable by two chains of equal cost (1-3-5-8 and 1-3-2-5-8).
    assert path_cost(graph, build_path(predecessors, 1, 8)) == 11
    assert build_path(predecessors, 1, 99) is None
    print("self-test: OK (distances, path costs and unreachable handling)")


if __name__ == "__main__":
    if "--test" in sys.argv:
        self_test()
        sys.exit(0)

    try:
        graph = read_graph(GRAPH_FILE)
    except FileNotFoundError:
        sys.exit(f"Input file not found: {GRAPH_FILE}\n"
                 'Format: one "u v weight" edge per line, "-1" to stop.')

    if not graph:
        sys.exit(f"No edge found in {GRAPH_FILE}")
    if 1 not in graph:
        sys.exit("Start vertex 1 is not in the graph")

    print_results(graph, 1)
