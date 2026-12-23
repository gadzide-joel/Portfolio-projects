# Particle Kinematics and Arc Length Calculation

This script analyzes the planar trajectory `r(t) = (cos(-t), sin(2t))` by plotting a sub-segment with its velocity vectors, computing the arc length numerically with `scipy.integrate.quad`, and plotting the full curve on `[0, 5.8]`. The derivative used in code is `v(t) = r'(t) = (-sin(t), 2cos(2t))` (an earlier version of this readme wrote the wrong sign for `v_x`).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **File:** [`Particle Kinematics and Arc Length Calculation.py`](./Particle%20Kinematics%20and%20Arc%20Length%20Calculation.py).
- **Part A (`t ∈ [2, 5]`):**
  - Plots `x_A = cos(-t)`, `y_A = sin(2t)` over 1000 points with `axis('equal')` and markers for `t=2` and `t=5`.
  - Plots velocity arrows via `plt.quiver` at 30 points using `U = np.sin(-T)` (`= -sin(T)`) and `V = 2 * np.cos(2 * T)`.
  - Integrates `speed_norm(t) = sqrt((-sin(t))² + (2cos(2t))²)` with `quad(speed_norm, 2, 5)`.
- **Part B (`t ∈ [0, 5.8]`):**
  - Plots the complete 2D curve on `[0, 5.8]` with start and end markers. (For the variant with a 3D Part B, see [`Applied Kinematics and Numerical Integration in Python`](../Applied%20Kinematics%20and%20Numerical%20Integration%20in%20Python/readme.md).)

## Included figures

- [`Mobile Trajectory between t=2 and t=5.png`](./Mobile%20Trajectory%20between%20t%3D2%20and%20t%3D5.png)
- [`Mobile Velocity Vector Field.png`](./Mobile%20Velocity%20Vector%20Field.png)
- [`Mobile Trajectory between t=0 and t=5.8.png`](./Mobile%20Trajectory%20between%20t%3D0%20and%20t%3D5.8.png)

## Run and verified output

```bash
python "03-numerical-and-scientific/Particle Kinematics and Arc Length Calculation/Particle Kinematics and Arc Length Calculation.py"
```

Executed locally with Python 3.12 (`MPLBACKEND=Agg`, `rc=0`):

```text
The distance traveled between t=2 and t=5 is: 4.46398008727881
```

Requires `numpy`, `matplotlib`, and `scipy`.

[← Back to 03-numerical-and-scientific](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce script étudie la trajectoire plane `r(t) = (cos(-t), sin(2t))` de vitesse `v(t) = (-sin(t), 2cos(2t))` (l'ancien readme avait une erreur de signe sur `v_x`, corrigée ici).

- Partie A (`t ∈ [2, 5]`) : tracé de la portion de courbe, champ de vecteurs vitesse (`quiver`) et longueur d'arc via `scipy.integrate.quad(speed_norm, 2, 5)`.
- Partie B (`t ∈ [0, 5.8]`) : courbe 2D complète. Les 3 figures PNG sont jointes.
- Exécuté localement (`MPLBACKEND=Agg`, `rc=0`) : distance `4.46398008727881`.
