# 02 — Health Costs Regression

This notebook builds a dense Keras regression model to predict individual medical expenses from tabular demographic data. It is the second project of the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification ([PDF certificate](../../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **Notebook:** [`fcc_predict_health_costs_with_regression.ipynb`](./fcc_predict_health_costs_with_regression.ipynb) (4 cells).
- **Data & preprocessing:** Fetches `insurance.csv` via `!wget`, drops `region`, maps `sex` (`female` → `0`, `male` → `1`) and `smoker` (`no` → `0`, `yes` → `1`), splits 80/20 (`sample(frac=0.8, random_state=0)`), and pops `expenses` as the target.
- **Model:** `keras.Sequential` with three `Dense(64, activation='relu')` layers and a linear `Dense(1)` output, compiled with `loss='mse'`, `optimizer=tf.keras.optimizers.RMSprop(0.001)`, and `metrics=['mae', 'mse']`.
- **Training & evaluation:** Trains for `EPOCHS = 1000` with `validation_split=0.2` and `tfdocs.modeling.EpochDots()`, then evaluates against the challenge threshold (`mae < 3500`) and scatters true vs. predicted values on `[0, 50000]`.

## Running and limits

```bash
jupyter notebook 02-ml-and-data/02-health-costs-regression/fcc_predict_health_costs_with_regression.ipynb
```

Local limit: neither `tensorflow` nor `tensorflow_docs` is installed in this environment, and `tensorflow_docs` is not listed in [`02-ml-and-data/requirements.txt`](../requirements.txt). The notebook also calls `!wget` to download `insurance.csv`, so it was not re-executed locally.

[← Back to 02-ml-and-data](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce notebook implémente un modèle de régression Keras pour estimer les dépenses de santé (`expenses`) à partir du jeu `insurance.csv` (certification freeCodeCamp *Machine Learning with Python*).

- Prétraitement dans [`fcc_predict_health_costs_with_regression.ipynb`](./fcc_predict_health_costs_with_regression.ipynb) : suppression de `region`, encodage binaire de `sex` et `smoker`, découpage 80/20 (`random_state=0`).
- Modèle : trois couches `Dense(64, relu)` + `Dense(1)`, optimiseur `RMSprop(0.001)`, perte `mse`, `1000` époques (`validation_split=0.2`), vérification finale `mae < 3500`.
- Limite locale : `tensorflow` et `tensorflow_docs` ne sont pas installés ici (et `tensorflow_docs` manque dans [`requirements.txt`](../requirements.txt)) ; le notebook télécharge aussi `insurance.csv` via `!wget` et n'a pas été relancé localement.
