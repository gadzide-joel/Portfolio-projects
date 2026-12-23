"""Undirected graph kept in two representations at once.

- adjacency list: cheap to walk the neighbours of a vertex
- adjacency matrix: O(1) answer to "are u and v connected?"

graph.txt holds one "u v" pair per line, "-1" stops the file. Vertices are
numbered implicitly from 0 up to the largest index found.
"""
import sys
from pathlib import Path

GRAPH_FILE = Path(__file__).with_name("graph.txt")


class Graph:
    def __init__(self, order):
        self.order = order
        self.adj_list = {vertex: [] for vertex in range(order)}
        self.adj_matrix = [[0] * order for _ in range(order)]

    def _in_range(self, vertex):
        return 0 <= vertex < self.order

    def add_edge(self, u, v):
        if not self._in_range(u) or not self._in_range(v):
            return False
        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)
        if u not in self.adj_list[v]:
            self.adj_list[v].append(u)
        self.adj_matrix[u][v] = 1
        self.adj_matrix[v][u] = 1
        return True

    def are_adjacent(self, u, v):
        if not self._in_range(u) or not self._in_range(v):
            return False
        return self.adj_matrix[u][v] == 1

    def display(self):
        print("\nAdjacency list")
        for vertex in sorted(self.adj_list):
            print(f"  {vertex}: {sorted(self.adj_list[vertex])}")

        print("\nAdjacency matrix")
        print("    " + " ".join(str(i) for i in range(self.order)))
        for row in range(self.order):
            print(f"  {row}: " + " ".join(str(value) for value in self.adj_matrix[row]))


def read_graph(path):
    """Build the graph from the edge list; None when the file holds no edge."""
    edges = []
    highest = -1
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            if line.strip() == "-1":
                break
            try:
                u, v = map(int, line.split())
            except ValueError:
                continue  # blank or comment line
            edges.append((u, v))
            highest = max(highest, u, v)

    if highest < 0:
        return None

    graph = Graph(highest + 1)
    for u, v in edges:
        graph.add_edge(u, v)
    return graph


def check_adjacency(graph):
    while True:
        try:
            raw = input(f"\nFirst vertex (0-{graph.order - 1}, -1 to quit): ").strip()
            if raw == "-1":
                return
            u = int(raw)
            v = int(input(f"Second vertex (0-{graph.order - 1}): ").strip())
        except ValueError:
            print("  Enter integers only.")
            continue

        if not (0 <= u < graph.order) or not (0 <= v < graph.order):
            print(f"  Vertices must be between 0 and {graph.order - 1}.")
        elif graph.are_adjacent(u, v):
            print(f"  {u} and {v} are adjacent.")
        else:
            print(f"  {u} and {v} are not adjacent.")


def main():
    try:
        graph = read_graph(GRAPH_FILE)
    except FileNotFoundError:
        sys.exit(f"Input file not found: {GRAPH_FILE}\n"
                 'Format: one "u v" edge per line, "-1" to stop.')
    if graph is None:
        sys.exit(f"No edge found in {GRAPH_FILE}")

    print(f"Graph loaded: {graph.order} vertices.")
    graph.display()
    check_adjacency(graph)
    print("\nDone.")


if __name__ == "__main__":
    main()
