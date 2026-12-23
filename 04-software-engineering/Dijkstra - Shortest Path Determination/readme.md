# Dijkstra - Shortest Path Determination

This Python project computes single-source shortest paths in a weighted undirected graph using Dijkstra's algorithm backed by a priority queue (`heapq`). It was developed for graph theory coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **File Structure:** [`code python.py`](./code%20python.py) contains the algorithm and CLI interface; [`graph.txt`](./graph.txt) stores the edge list (`vertex1 vertex2 weight`, terminated by `-1`).
- **Graph Parsing (`read_graph`):** Reads the edge list into an adjacency dictionary of dictionaries (`{u: {v: weight}}`), automatically ensuring undirected symmetry.
- **Dijkstra Engine (`dijkstra`):** Uses a min-heap priority queue (`heapq`) storing `(distance, vertex)`, relaxing edges and maintaining a `predecessors` mapping for path reconstruction while ignoring stale heap entries.
- **Self-Test Mode (`--test`):** Verifies correctness against a hand-checked reference graph, confirming exact distance dictionaries, path reachability, cost consistency, and handling of tied minimum-cost paths (such as vertex 8).

## Run and Verified Output

```bash
# Run internal self-tests
python "04-software-engineering/Dijkstra - Shortest Path Determination/code python.py" --test

# Run on graph.txt
python "04-software-engineering/Dijkstra - Shortest Path Determination/code python.py"
```

Executed locally with Python 3.12 (`rc=0`):
- Self-test passed successfully (`self-test: OK`).
- Running without arguments correctly parses `graph.txt` and prints the distance and path table from source vertex 1.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce script Python calcule les plus courts chemins à source unique dans un graphe pondéré non orienté en implémentant l'algorithme de Dijkstra avec une file de priorité (`heapq`).

- Fichiers : [`code python.py`](./code%20python.py) (implémentation et tests) et [`graph.txt`](./graph.txt) (liste des arêtes).
- Algorithme : dictionnaire d'adjacence, file de priorité `heapq` pour le relâchement des arêtes, et reconstruction des chemins par prédécesseurs.
- Mode de vérification : l'option `--test` valide l'algorithme sur un graphe de référence en vérifiant les coûts et la cohérence des chemins.
- Exécuté localement avec Python 3.12 (`rc=0`) : le test unitaire interne passe avec succès et le calcul sur `graph.txt` affiche la table des distances.
