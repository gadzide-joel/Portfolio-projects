# 03 — SMS Spam Classifier

This notebook trains a neural text classifier in Keras to label SMS messages as `ham` or `spam` and expose a `predict_message` helper. It is the third project of the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification ([PDF certificate](../../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **Notebook:** [`fcc_sms_text_classification.ipynb`](./fcc_sms_text_classification.ipynb) (6 cells).
- **Data & tokenization:** Downloads `train-data.tsv` and `valid-data.tsv` via `!wget`, maps `ham` → `0` and `spam` → `1`, fits a Keras `Tokenizer()` on training messages, computes `max_len` from the longest training message, and applies `pad_sequences(..., padding="post")`.
- **Model:** `Sequential` with `Embedding(vocab_size, 16, input_length=max_len)`, `GlobalAveragePooling1D()`, `Dense(24, activation="relu")`, and `Dense(1, activation="sigmoid")`, compiled with `binary_crossentropy`, `adam`, and `accuracy`, trained for `epochs=20`.
- **Inference & check:** `predict_message(pred_text)` returns `[float(pred), label]` with a `0.5` threshold; `test_predictions()` verifies 7 sample messages against expected `ham`/`spam` labels.

## Running and limits

```bash
jupyter notebook 02-ml-and-data/03-sms-spam-classifier/fcc_sms_text_classification.ipynb
```

Local limit: `tensorflow` and `tensorflow_datasets` (imported in cell 0) are not installed in this environment, and `tensorflow_datasets` is not listed in [`02-ml-and-data/requirements.txt`](../requirements.txt). The notebook relies on `!wget` to download the TSV files, so it was not re-executed locally.

[← Back to 02-ml-and-data](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce notebook entraîne un classificateur de SMS (`ham` / `spam`) en Keras pour la certification freeCodeCamp *Machine Learning with Python*.

- Prétraitement dans [`fcc_sms_text_classification.ipynb`](./fcc_sms_text_classification.ipynb) : téléchargement de `train-data.tsv` et `valid-data.tsv`, `Tokenizer` ajusté sur le train et `pad_sequences(..., padding="post")`.
- Architecture : `Embedding(vocab_size, 16)` → `GlobalAveragePooling1D` → `Dense(24, relu)` → `Dense(1, sigmoid)`, entraîné 20 époques (`adam`, `binary_crossentropy`).
- `predict_message` renvoie `[probabilité, label]` et `test_predictions` vérifie 7 exemples.
- Limite locale : `tensorflow` et `tensorflow_datasets` (importé dans la cellule 0, absent de [`requirements.txt`](../requirements.txt)) ne sont pas installés ici ; le notebook n'a pas été relancé localement.
