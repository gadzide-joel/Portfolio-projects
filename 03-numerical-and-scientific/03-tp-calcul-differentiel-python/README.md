# Differential Calculus Lab (Python)

Two Python scripts extracted from applied mathematics lab notebooks at École Polytechnique de Lomé (June 2024) to inspect rational and trigonometric limits both symbolically and numerically. They cover asymptotes, one-sided limits, plotting, and formatted convergence tables.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- [`tp_fonctions_limites_courbes.py`](./tp_fonctions_limites_courbes.py) (from *tp de fonction, limite, courbe-Copy2*):
  - Studies `f(x) = (3x² - 4) / (x² - 1)` symbolically with `sympy`, plots it globally and on `[1.5, 10]` and `[-10, -2]` (`sp.plot`), and evaluates numerical sequences approaching `+∞`, `-∞`, `-1⁻`, `-1⁺`, `1⁻`, and `1⁺`.
  - Computes `sp.limit(sin(x)/x, x, 0)` and plots `g_num(val) = np.sin(val) / val` on `np.linspace(-10, 10, 100)`.
  - Computes the one-sided limits of `h(x) = 1 / x` at `0⁻` and `0⁺` via `sp.limit`.
- [`calcul_differentiel_tabulate.py`](./calcul_differentiel_tabulate.py) (from *Calcul différentiel*):
  - Defines `afficher_tableau(x_labels, x_vals, conclusion)` to print `f(x) = (3x² - 4) / (x² - 1)` as `fancy_grid` tables using `tabulate` for `x → +∞`, `x → -∞`, `x → -1⁻`, and `x → -1⁺`.
  - Calls `sys.stdout.reconfigure(encoding="utf-8")` so box-drawing characters print cleanly on Windows consoles.
- [`requirements.txt`](./requirements.txt): `sympy`, `numpy`, `matplotlib`, `tabulate`.

## Run and verified output

```bash
cd "03-numerical-and-scientific/03-tp-calcul-differentiel-python"
pip install -r requirements.txt
python calcul_differentiel_tabulate.py
python tp_fonctions_limites_courbes.py
```

Both scripts ran locally with Python 3.12 (`rc=0`; `tp_fonctions_limites_courbes.py` tested with `MPLBACKEND=Agg`). In `calcul_differentiel_tabulate.py`, `f(x)` approaches `3` at `±10^6`, `-499997` at `-(1+10^-6)`, and `500003` at `-1+10^-6`. Notice `np.linspace(-10, 10, 100)` uses an even point count, so it avoids dividing directly by `x = 0` in `g_num`.

[← Back to 03-numerical-and-scientific](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Deux scripts Python issus de TP de mathématiques appliquées à l'École Polytechnique de Lomé (juin 2024) pour étudier symboliquement et numériquement des limites et asymptotes.

- [`tp_fonctions_limites_courbes.py`](./tp_fonctions_limites_courbes.py) : étude de `(3x² - 4)/(x² - 1)` (`sympy.plot` et substitutions numériques), limite et tracé de `sin(x)/x` et limites à gauche/droite de `1/x` en `0`.
- [`calcul_differentiel_tabulate.py`](./calcul_differentiel_tabulate.py) : tableaux `tabulate` (`fancy_grid`, sortie UTF-8 forcée sous Windows) pour `(3x² - 4)/(x² - 1)`.
- Exécutés localement (`rc=0`, avec `MPLBACKEND=Agg` pour le script graphique).
