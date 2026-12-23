# Python Project: Dijkstra's Shortest Path Algorithm

Computes the shortest path from a single source vertex to every other vertex of a weighted, undirected graph.

## Files

- `code python.py` — implementation (heap-based Dijkstra, path reconstruction, result table).
- `graph.txt` — the graph itself: one `vertex1 vertex2 weight` line per edge, `-1` ends the file.

## Usage

```
python "code python.py"          # read graph.txt and print the distance/path table
python "code python.py" --test   # check the implementation on a known graph
```

## How it works

- `read_graph` turns the edge list into an adjacency dict `{vertex: {neighbour: weight}}`.
- `dijkstra` relaxes edges with a `heapq` min-heap and keeps a predecessor for each vertex.
- `build_path` walks the predecessor chain backwards to rebuild the actual route.
- `path_cost` re-adds the edge weights of a rebuilt path, which is what the self-test uses to
  confirm the table and the paths agree.

Two different routes can share the same total cost (vertex 8 in the sample graph), so the test
checks path *costs* rather than one specific chain.
