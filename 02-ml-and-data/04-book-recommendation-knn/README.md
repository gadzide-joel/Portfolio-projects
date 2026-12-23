# 04 — Book Recommendation Engine (KNN)

This notebook implements collaborative filtering over the Book-Crossings dataset to suggest five similar titles for a given book using cosine distance. It is the fourth project of the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification ([PDF certificate](../../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **Notebook:** [`fcc_book_recommendation_knn.ipynb`](./fcc_book_recommendation_knn.ipynb) (4 cells).
- **Data loading:** Downloads and unzips `book-crossings.zip` (`!wget`, `!unzip`), reads `BX-Books.csv` and `BX-Book-Ratings.csv` (`ISO-8859-1`, semicolon-separated).
- **Filtering & matrix:** Keeps users with `>= 200` ratings and ISBNs with `>= 100` ratings, builds a pivot table indexed by `isbn` and columns by `user` (`aggfunc='mean'`, missing values filled with `0`), and converts it to a `scipy.sparse.csr_matrix`.
- **Model & lookup:** Fits `NearestNeighbors(metric='cosine', algorithm='brute')`. `get_recommends(book)` selects the most-rated ISBN matching `book`, queries `n_neighbors=6`, skips the book itself (index `0`), and returns the 5 neighbors as `[title, distance]` in reversed order (`recs[::-1]`).

## Running and limits

```bash
jupyter notebook 02-ml-and-data/04-book-recommendation-knn/fcc_book_recommendation_knn.ipynb
```

Local limit: although `numpy`, `pandas`, `scipy`, `matplotlib`, and `scikit-learn` are installed locally, the notebook uses `!wget` and `!unzip` to download the Book-Crossings archive and was not re-executed here (no local copy of the CSV files is stored in the repository).

[← Back to 02-ml-and-data](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce notebook met en place un moteur de recommandation de livres par filtrage collaboratif sur le jeu Book-Crossings (certification freeCodeCamp *Machine Learning with Python*).

- Dans [`fcc_book_recommendation_knn.ipynb`](./fcc_book_recommendation_knn.ipynb) : filtrage des utilisateurs (`>= 200` notes) et des livres (`>= 100` notes), table pivot `isbn × user` convertie en `csr_matrix`, puis `NearestNeighbors(metric='cosine', algorithm='brute')`.
- `get_recommends(book)` sélectionne l'ISBN le plus noté pour le titre demandé, récupère les 6 plus proches voisins, exclut le livre lui-même et retourne les 5 autres inversés (`[titre, distance]`).
- Limite locale : les fichiers CSV ne sont pas dans le dépôt et le notebook utilise `!wget`/`!unzip` ; il n'a donc pas été réexécuté ici.
