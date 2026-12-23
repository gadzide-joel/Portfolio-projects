# Numerical & Scientific Computing

This folder collects my Python scripts and Jupyter notebooks for applied mathematics, numerical methods, and kinematics — mostly from coursework at École Polytechnique de Lomé. They rely on `numpy`, `scipy`, `matplotlib`, `sympy`, and `tabulate`.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Projects and notebooks

| Item | Main file(s) | Focus | Local status |
| --- | --- | --- | --- |
| [03-tp-calcul-differentiel-python](./03-tp-calcul-differentiel-python/README.md) | `tp_fonctions_limites_courbes.py`, `calcul_differentiel_tabulate.py` | Limits, asymptotes of `(3x² - 4)/(x² - 1)`, `sin(x)/x`, `1/x`, and convergence tables (June 2024). | Ran (`rc=0` with `MPLBACKEND=Agg`). |
| [Applied Kinematics and Numerical Integration in Python](./Applied%20Kinematics%20and%20Numerical%20Integration%20in%20Python/readme.md) | `main.py` | 2D trajectory `r(t) = (cos(-t), sin(2t))`, velocity `quiver`, arc length (`L = 4.4640`), plus a 3D trajectory. | Ran (`rc=0` with `MPLBACKEND=Agg`). |
| [Applied Numerical Methods and Kinematic Analysis](./Applied%20Numerical%20Methods%20and%20Kinematic%20Analysis/readme.md) | `Code_Python_Probleme1.py`, `Code_Python_Probleme2.py` | Corridor minimum-length optimization (`L_min = 4.9567 m`) and four-bar linkage Newton solver. | Ran (`rc=0` with `MPLBACKEND=Agg`). |
| [Applied Numerical Methods in Calculus and Algebra](./Applied%20Numerical%20Methods%20in%20Calculus%20and%20Algebra/readme.md) | `Exercise 1..4_*.py` | `L1`/`L2` unit balls, gradient descent on `(x + y)(y + 1)`, tangent plane to `x² + y² + z³ = 10`, and 2D domains. | Ran (`rc=0` with `MPLBACKEND=Agg`). |
| [Graphical Visualization of Multivariable Functions](./Graphical%20Visualization%20of%20Multivariable%20Functions/readme.md) | `code python.py` | 3D surfaces and contour plots for `f(x, y) = x² + y²` and `g(x, y) = |x| + |y|`. | Ran (`rc=0` with `MPLBACKEND=Agg`). |
| [Particle Kinematics and Arc Length Calculation](./Particle%20Kinematics%20and%20Arc%20Length%20Calculation/readme.md) | `Particle Kinematics and Arc Length Calculation.py` | 2D kinematics on `t ∈ [2, 5]` (`L = 4.46398...`), quiver field, and full 2D curve on `t ∈ [0, 5.8]` with saved PNGs. | Ran (`rc=0` with `MPLBACKEND=Agg`). |
| [`Numerical Analysis & Symbolic Computation (Python).ipynb`](./Numerical%20Analysis%20%26%20Symbolic%20Computation%20(Python).ipynb) | Notebook (1 code cell) | Lagrange, Newton divided differences, Vandermonde, Gauss-Seidel, SOR (`omega = 0.5, 1.0, 1.25`), RK2, RK4, right-rectangle integral (`∫ x² dx` on `[5, 11]`). | Stored outputs present; not re-executed here. |
| [`Symbolic Matrix Analysis and Linear System Resolution (SymPy).ipynb`](./Symbolic%20Matrix%20Analysis%20and%20Linear%20System%20Resolution%20(SymPy).ipynb) | Notebook (9 cells) | Symbolic 3×3 matrix `A`: determinant, rank, RREF, inversion `A⁻¹B`, and augmented matrix `[A | B]` RREF with SymPy. | Not re-executed here. |

## Running

All scripts call `plt.show()`, so run them interactively to inspect plots, or prefix `MPLBACKEND=Agg` (PowerShell: `$env:MPLBACKEND='Agg'`) to verify console output without opening windows.

[← Back to portfolio root](../README.md)

---

## Version française

Ce dossier rassemble mes scripts Python et notebooks Jupyter de mathématiques appliquées, d'analyse numérique et de cinématique (`numpy`, `scipy`, `matplotlib`, `sympy`, `tabulate`), issus pour l'essentiel de mes travaux à l'École Polytechnique de Lomé.

- Six sous-dossiers Python couvrent les limites et tableaux de convergence, les trajectoires 2D/3D et longueurs d'arc, l'optimisation d'une longueur dans un couloir, un mécanisme à quatre barres, les normes `L1`/`L2`, la descente de gradient, les surfaces de niveau/plans tangents, les domaines de définition et les courbes de niveau.
- Deux notebooks couvrent respectivement l'interpolation (Lagrange, Newton, Vandermonde), Gauss-Seidel/SOR, RK2/RK4, l'intégration par rectangles à droite, et la résolution symbolique de systèmes linéaires 3×3 avec SymPy.

Tous les scripts `.py` ont été exécutés localement sans erreur (`rc=0`) en mode non interactif (`MPLBACKEND=Agg`) ; en usage normal, `plt.show()` ouvre les fenêtres graphiques.
