# Graphical Visualization of Multivariable Functions

This script compares two two-variable functions by plotting their 3D surfaces alongside their 2D level curves (`contour`) using NumPy and Matplotlib. Exported PNG images of the three figures are kept in the same folder.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **File:** [`code python.py`](./code%20python.py).
- `plot_functions()`: builds a `100×100` meshgrid on `[-4, 4]²` and renders side-by-side 3D surfaces for `f(x, y) = x² + y²` (paraboloid, `viridis`) and `g(x, y) = |x| + |y|` (square pyramid, `plasma`).
- `plot_level_curves_f()`: plots concentric circular contours of `f(x, y)` on `[-5, 5]²` at `levels = [1, 4, 9, 16]` with `plt.axis('equal')`.
- `plot_level_curves_g()`: plots diamond-shaped contours of `g(x, y) = |x| + |y|` on `[-5, 5]²` at `levels = [1, 2, 3, 4]` with `plt.axis('equal')`.

## Included figures

- [`3D Representation of functions f and g.png`](./3D%20Representation%20of%20functions%20f%20and%20g.png)
- [`Level Curves of f(x, y) = x² + y².png`](./Level%20Curves%20of%20f(x,%20y)%20%3D%20x%C2%B2%20%2B%20y%C2%B2.png)
- [`Level Curves of g(x, y) = x + y.png`](./Level%20Curves%20of%20g(x,%20y)%20%3D%20x%20%2B%20y.png) *(the filename drops the absolute-value bars; the plotted function in code is `|x| + |y|`)*.

## Run and status

```bash
python "03-numerical-and-scientific/Graphical Visualization of Multivariable Functions/code python.py"
```

Executed locally with Python 3.12 (`MPLBACKEND=Agg`, `rc=0`, no stdout). Run without `MPLBACKEND=Agg` to view the three interactive Matplotlib windows. Requires `numpy` and `matplotlib`.

[← Back to 03-numerical-and-scientific](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce script ([`code python.py`](./code%20python.py)) représente en 3D et par courbes de niveau deux fonctions de deux variables avec `numpy` et `matplotlib` :

- `plot_functions()` : surfaces 3D de `f(x, y) = x² + y²` et `g(x, y) = |x| + |y|` sur `[-4, 4]²`.
- `plot_level_curves_f()` : cercles pour `k ∈ {1, 4, 9, 16}` (`axis('equal')`).
- `plot_level_curves_g()` : losanges pour `k ∈ {1, 2, 3, 4}` (le fichier PNG associé s'appelle `Level Curves of g(x, y) = x + y.png`, sans les barres de valeur absolue).

Exécuté localement (`MPLBACKEND=Agg`, `rc=0`).
