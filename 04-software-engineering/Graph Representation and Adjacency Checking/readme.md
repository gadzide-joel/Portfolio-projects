# Graph Representation and Adjacency Checking

This Python project demonstrates the duality of graph data structures by maintaining an undirected graph in two complementary representations at the same time: an adjacency list and an adjacency matrix. It was developed for graph theory coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **File Structure:** [`code.py`](./code%20python.py) (main program), [`graph.txt`](./graph.txt) (edge list `u v` terminated by `-1`), and [`Trace.txt`](./Trace.txt) (sample execution output).
- **Dual Representation (`Graph` class):**
  - **Adjacency List (`dict` of lists):** Provides efficient traversal (`O(degree(v))`) for graph-walking algorithms like BFS or DFS.
  - **Adjacency Matrix (2D list):** Provides `O(1)` constant-time answers to queries asking whether two vertices are connected (`are_adjacent`).
- **Interactive Validation (`check_adjacency`):** Prompts the user for pairs of vertices in a loop, handling non-integer inputs and out-of-range indices gracefully without crashing.

## Run and Verified Output

```bash
python "04-software-engineering/Graph Representation and Adjacency Checking/code.py"
```

Tested locally with Python 3.12 (`rc=0`). Piping test queries (`1 0`, `1 1`, `-1`) correctly confirms adjacency (`1 and 0 are adjacent`, `1 and 1 are not adjacent`) and terminates cleanly.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet Python illustre la double représentation des graphes non orientés en stockant simultanément une liste d'adjacence et une matrice d'adjacence.

- Fichiers : [`code.py`](./code%20python.py), [`graph.txt`](./graph.txt) et [`Trace.txt`](./Trace.txt).
- Choix techniques : la liste d'adjacence permet de parcourir facilement les voisins (`O(deg(v))`), tandis que la matrice 2D offre un accès en `O(1)` pour tester l'adjacence (`are_adjacent`).
- Interface interactive : le programme invite l'utilisateur à tester des paires de sommets avec une validation stricte des entrées.
- Exécuté localement avec Python 3.12 (`rc=0`).
