# Applied Numerical Methods and Kinematic Analysis

Two Python scripts apply Newton's method to geometry and planar mechanics problems: finding the maximum rigid-object length that fits around an angled corridor, and solving the implicit loop-closure equation of a four-bar linkage. Reference diagrams and exported plots are stored alongside the scripts.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- [`Code_Python_Probleme1.py`](./Code_Python_Probleme1.py) — Corridor turn optimization (`l1 = 1.0 m`, `l2 = 1.5 m`, `gamma = 120°`):
  - Defines `L(alpha) = l1 / np.sin(alpha) + l2 / np.sin(gamma + alpha)` and plots it on `[0.01, π - gamma - 0.01]`.
  - Defines the derivative `L_prime(alpha)` and calls `scipy.optimize.newton(L_prime, alpha_guess, maxiter=100)` starting from `(π - gamma) / 2 = 30.00°`.
  - Forces UTF-8 stdout (`sys.stdout.reconfigure(encoding="utf-8")`) so `α` prints cleanly on Windows consoles.
- [`Code_Python_Probleme2.py`](./Code_Python_Probleme2.py) — Four-bar linkage (`a1 = 10`, `a2 = 13`, `a3 = 8`, `a4 = 10` cm):
  - Defines `f(alpha, beta)` (loop-closure residual) and `df(alpha, beta)` (`∂f/∂α`).
  - Implements `newton_method(beta, x0, tol=1e-6, max_iter=100)` returning `np.nan` if `|dfx| < 1e-12` or the final residual exceeds `10 * tol`.
  - Sweeps 20 values of `β ∈ [0°, 180°]` from two initial guesses (`x0 = 2π/3` and `x0 = -1`) to plot the two kinematic solution branches while masking `NaN` entries.

## Included figures

- Problem 1: [`Corridor.jpg`](./Corridor.jpg), [`Optimal_Length_Function_L_alpha_Graph.png.jpg`](./Optimal_Length_Function_L_alpha_Graph.png.jpg) (note the original `.png.jpg` double extension).
- Problem 2: [`Four-Bar Linkage Kinematic Analysis.jpg`](./Four-Bar%20Linkage%20Kinematic%20Analysis.jpg), [`Graphical representation of Val1 and Val2 as a function of beta on the same graph.jpg`](./Graphical%20representation%20of%20Val1%20and%20Val2%20as%20a%20function%20of%20beta%20on%20the%20same%20graph.jpg).

## Run and verified output

```bash
python "03-numerical-and-scientific/Applied Numerical Methods and Kinematic Analysis/Code_Python_Probleme1.py"
python "03-numerical-and-scientific/Applied Numerical Methods and Kinematic Analysis/Code_Python_Probleme2.py"
```

Both scripts ran locally with Python 3.12 (`MPLBACKEND=Agg`, `rc=0`). Problem 1 output:

```text
The optimal angle α is: 27.1345 degrees (0.4736 radians)
The Minimum Length L_min (Maximum vehicle length L_max) is: 4.9567 m
```

Problem 2 printed the table of `α` values for `β` from `0` to `π` rad (starting at `0.2408` and `-0.2408` for `β = 0`). Requires `numpy`, `matplotlib`, and `scipy` (for Problem 1).

[← Back to 03-numerical-and-scientific](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Deux scripts Python utilisent la méthode de Newton sur des problèmes de géométrie et de cinématique :

- [`Code_Python_Probleme1.py`](./Code_Python_Probleme1.py) : longueur maximale d'un objet passant un couloir (`l1 = 1.0 m`, `l2 = 1.5 m`, `γ = 120°`) via `scipy.optimize.newton` sur `L'(α)`. Résultat vérifié localement : `α = 27.1345°` (`0.4736 rad`), `L_min = 4.9567 m`.
- [`Code_Python_Probleme2.py`](./Code_Python_Probleme2.py) : fermeture géométrique `f(α, β) = 0` d'un mécanisme à quatre barres (`10, 13, 8, 10 cm`) résolue par `newton_method` avec deux initialisations (`2π/3` et `-1`) sur 20 angles `β ∈ [0°, 180°]`.
- Les deux scripts s'exécutent localement sans erreur (`MPLBACKEND=Agg`, `rc=0`). À noter : l'image du problème 1 porte l'extension double `Optimal_Length_Function_L_alpha_Graph.png.jpg`.
