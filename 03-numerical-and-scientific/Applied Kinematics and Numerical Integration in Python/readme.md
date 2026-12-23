# Applied Kinematics and Numerical Integration in Python

This script visualizes a particle's 2D planar motion, instantaneous velocity vector field, numerical arc length, and a separate 3D parametric curve using NumPy, Matplotlib, and SciPy. Unlike the sibling folder [`Particle Kinematics and Arc Length Calculation`](../Particle%20Kinematics%20and%20Arc%20Length%20Calculation/readme.md), Part B here plots a 3D trajectory rather than the full 2D curve.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **File:** [`main.py`](./main.py).
- **Part A — 2D motion (`t ∈ [2, 5]`):**
  - Trajectory `r(t) = (cos(-t), sin(2t))` sampled over 1000 points with start (`t=2`, red) and end (`t=5`, green) markers.
  - Velocity vector field plotted with `plt.quiver` over 30 points: `U_vel = np.sin(-T_quiver)` (which equals `-sin(t)`) and `V_vel = 2 * np.cos(2 * T_quiver)`.
  - `speed_norm(t)` computes `sqrt(sin²(t) + 4 cos²(2t))`, integrated numerically with `scipy.integrate.quad(speed_norm, 2, 5)`.
- **Part B — 3D motion (`t ∈ [0, 5.8]`):**
  - Parametric curve `(cos(t), -sin(2t + π/3), t²)` sampled over 1000 points on a `projection='3d'` Matplotlib axis.

## Run and verified output

```bash
python "03-numerical-and-scientific/Applied Kinematics and Numerical Integration in Python/main.py"
```

Executed locally with Python 3.12 (`MPLBACKEND=Agg`, `rc=0`):

```text
Total distance traveled between t=2 and t=5 is: L = 4.4640 units (Integration Error: 1.27e-12)
```

Note: run without `MPLBACKEND=Agg` to open the three interactive Matplotlib figures. No `requirements.txt` is in this subfolder; it needs `numpy`, `matplotlib`, and `scipy`.

[← Back to 03-numerical-and-scientific](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce script trace une trajectoire plane 2D, son champ de vecteurs vitesse, sa longueur d'arc par intégration numérique, puis une trajectoire 3D distincte (à la différence de [`Particle Kinematics and Arc Length Calculation`](../Particle%20Kinematics%20and%20Arc%20Length%20Calculation/readme.md), dont la partie B reste en 2D).

- Partie A (`main.py`, `t ∈ [2, 5]`) : `r(t) = (cos(-t), sin(2t))`, champ `quiver` avec `v(t) = (-sin(t), 2cos(2t))` (`np.sin(-t)`), intégrale de `speed_norm` par `scipy.integrate.quad`.
- Partie B (`t ∈ [0, 5.8]`) : courbe 3D `(cos(t), -sin(2t + π/3), t²)`.
- Exécuté localement (`MPLBACKEND=Agg`, `rc=0`) : `L = 4.4640` (erreur estimée `1.27e-12`).
