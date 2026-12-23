# Graph Representation and Adjacency Checking

An undirected graph kept in two representations at the same time, to show the trade-off between them:

| Representation | Cost | Used for |
| --- | --- | --- |
| adjacency list (`dict`) | O(degree(v)) | walking neighbours (BFS/DFS) |
| adjacency matrix (2D list) | O(1) | answering "are u and v connected?" |

## Files

- `code.py` — `Graph` class, file reader, interactive adjacency check.
- `graph.txt` — one `u v` pair per line, `-1` stops the file. Vertices are numbered `0..max(u, v)`.
- `Trace.txt` — sample output of a full run.

## Usage

```
python code.py
```

The program prints both representations, then asks for two vertices until you enter `-1`.
Out-of-range vertices and non-integer input are rejected with a message instead of crashing.
