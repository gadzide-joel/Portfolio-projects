# Machine Learning with Python

This folder gathers the five projects for the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification ([PDF certificate](../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)). The four Jupyter notebooks are kept as cleaned `.ipynb` files targeting GitHub rendering, and the fifth project is a standalone Python package with `unittest` tests.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Projects

| Project | Entry file | What it implements | Local verification |
| --- | --- | --- | --- |
| [01-cat-dog-cnn](./01-cat-dog-cnn/README.md) | [`fcc_cat_dog.ipynb`](./01-cat-dog-cnn/fcc_cat_dog.ipynb) | Binary Keras CNN (`Conv2D`, `MaxPooling2D`, `Dropout(0.5)`, `Dense(512)`, `Dense(1, sigmoid)`) with `ImageDataGenerator` augmentation on `150x150` images. | Not run locally (`tensorflow` missing; downloads dataset via `wget`/`unzip`). |
| [02-health-costs-regression](./02-health-costs-regression/README.md) | [`fcc_predict_health_costs_with_regression.ipynb`](./02-health-costs-regression/fcc_predict_health_costs_with_regression.ipynb) | Dense Keras regression network (`64-64-64-1`, `RMSprop(0.001)`, `mse` loss, `1000` epochs) predicting `expenses` with a `mae < 3500` check. | Not run locally (`tensorflow` and `tensorflow_docs` missing; uses `wget`). |
| [03-sms-spam-classifier](./03-sms-spam-classifier/README.md) | [`fcc_sms_text_classification.ipynb`](./03-sms-spam-classifier/fcc_sms_text_classification.ipynb) | Keras text classifier (`Embedding`, `GlobalAveragePooling1D`, `Dense(24)`, `Dense(1, sigmoid)`) with `predict_message` and `test_predictions`. | Not run locally (`tensorflow` missing; downloads TSV files via `wget`). |
| [04-book-recommendation-knn](./04-book-recommendation-knn/README.md) | [`fcc_book_recommendation_knn.ipynb`](./04-book-recommendation-knn/fcc_book_recommendation_knn.ipynb) | Sparse `csr_matrix` pivot table + `NearestNeighbors(metric='cosine', algorithm='brute')` returning 5 neighbors in `get_recommends`. | Not run locally (not re-executed; downloads zip via `wget`/`unzip`). |
| [05-rock-paper-scissors](./05-rock-paper-scissors/README.md) | [`main.py`](./05-rock-paper-scissors/main.py) | Pattern-tracking `player` in `RPS.py` tested against `quincy`, `abbey`, `kris`, and `mrugesh` over 1000 games each. | Verified: `5/5` tests `OK` (`abbey` 87.5%, `kris` 100.0%, `mrugesh` 99.8%, `quincy` 99.9%). |

## Environment and run commands

```bash
# Run the Rock Paper Scissors unit tests (standard library only)
python 02-ml-and-data/05-rock-paper-scissors/main.py

# Dependencies for the four notebooks (install in a virtual environment)
pip install -r 02-ml-and-data/requirements.txt
```

Local check: `numpy`, `pandas`, `matplotlib`, and `scikit-learn` are installed in this Python 3.12 environment, while `tensorflow` and `seaborn` are missing. Also note that `02-health-costs-regression` imports `tensorflow_docs`, and `03-sms-spam-classifier` imports `tensorflow_datasets`, neither of which is listed in [`requirements.txt`](./requirements.txt). The four notebooks use shell magic (`!wget`, `!unzip`), which assumes a Unix-like environment or Colab/Linux.

[← Back to portfolio root](../README.md)

---

## Version française

Ce dossier rassemble les cinq projets de la certification freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) ([attestation PDF](../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)) :

- [01-cat-dog-cnn](./01-cat-dog-cnn/README.md) : CNN Keras binaire avec augmentation de données (`ImageDataGenerator`).
- [02-health-costs-regression](./02-health-costs-regression/README.md) : régression de frais médicaux avec réseau dense Keras (`RMSprop(0.001)`, `mse`).
- [03-sms-spam-classifier](./03-sms-spam-classifier/README.md) : classificateur de SMS spam/ham (`Embedding` + `GlobalAveragePooling1D`).
- [04-book-recommendation-knn](./04-book-recommendation-knn/README.md) : recommandation par plus proches voisins (`NearestNeighbors`, distance cosinus) sur matrice creuse `csr_matrix`.
- [05-rock-paper-scissors](./05-rock-paper-scissors/README.md) : agent adaptatif `player` dans `RPS.py`. Tests locaux exécutés via `python 02-ml-and-data/05-rock-paper-scissors/main.py` : 5/5 validés (`abbey` 87,5 %, `kris` 100,0 %, `mrugesh` 99,8 %, `quincy` 99,9 %).

Limite honnête : `tensorflow`, `seaborn`, `tensorflow_docs` et `tensorflow_datasets` ne sont pas installés localement (et ces deux derniers manquent dans [`requirements.txt`](./requirements.txt)) ; les quatre notebooks n'ont donc pas été réexécutés ici et utilisent `!wget`/`!unzip`.
