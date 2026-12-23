# Applied Numerical Methods in Calculus and Algebra

Four standalone Python scripts visualize norms, gradient descent, a level surface with its tangent plane, and 2D function domains using NumPy and Matplotlib. Exported PNG figures for each exercise sit in the same folder.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Exercises

1. **Norms L1 and L2** — [`Exercise 1_Norms (L1 and L2).py`](./Exercise%201_Norms%20(L1%20and%20L2).py)
   - Plots unit and radius-`1.5` balls for `L2` (circles sampled on 361 angles) and `L1` (diamonds through `(±r, 0)`, `(0, ±r)`), plus a 45° radial segment between radius `1` and `1.5` tailored to each norm (`(1/√2, 1/√2)` vs `(0.5, 0.5)`).
   - Figure: [`Graph of the Euclidean Norm and Norm 1 (MANHATTAN NORM) from Exercise 1.png`](./Graph%20of%20the%20Euclidean%20Norm%20and%20Norm%201%20(MANHATTAN%20NORM)%20from%20Exercise%201.png).
2. **Gradient Descent** — [`Exercise 2_Gradient Descent.py`](./Exercise%202_Gradient%20Descent.py)
   - Plots `f(x, y) = (x + y)(y + 1)` as a 3D surface and contour plot (`levels = [-10, 0, 10, 20]`).
   - Uses `gradient(x, y) = np.array([y + 1, x + 2*y + 1])` from `(x_cur, y_cur) = (3.0, 5.0)` with `learning_rate = 0.1` for `8` iterations, then overlays the trajectory on `contourf`/`contour`.
   - Figures: [`Graphs from Exercise 2.png`](./Graphs%20from%20Exercise%202.png), [`Display of Gradient Descent from Codeexo2.png`](./Display%20of%20Gradient%20Descent%20from%20Codeexo2.png).
3. **Level Surfaces and Tangent Planes** — [`Exercise 3_Level Surfaces and Tangent Planes.py`](./Exercise%203_Level%20Surfaces%20and%20Tangent%20Planes.py)
   - Solves `g(x, y, z) = x² + y² + z³ = 10` via `np.cbrt(10 - (X² + Y²))` on `[-3, 3]²` and plots the tangent plane at `B(3, 0, 1)` where `∇g(3, 0, 1) = (6, 0, 3)`, giving `Z_plan = -2*X + 7`.
   - Figures: [`Graph of the Level Surface of g(x,y,z) = 10 from Exercise 3.png`](./Graph%20of%20the%20Level%20Surface%20of%20g(x,y,z)%20%3D%2010%20from%20Exercise%203.png), [`Graph of the Tangent Plane at B(3,0,1) from Exercise 3.png`](./Graph%20of%20the%20Tangent%20Plane%20at%20B(3,0,1)%20from%20Exercise%203.png).
4. **Domain of Functions** — [`Exercise 4_Domain of Functions.py`](./Exercise%204_Domain%20of%20Functions.py)
   - Visualizes the closed unit disk for `f(x, y) = sqrt(1 - (x² + y²))` (`contourf` + circle boundary) and the masked region `(Y > 0) & (X² + Y² > 1)` for `h(x, y) = ln(y) / sqrt(x² + y² - 1)` (`scatter` + dashed excluded boundaries).
   - Figures: [`Graph of the Domain of Definition of Function 1 from Exercise 4.png`](./Graph%20of%20the%20Domain%20of%20Definition%20of%20Function%201%20from%20Exercise%204.png), [`Graph of the Domain of Definition of Function 2 from Exercise 4.png`](./Graph%20of%20the%20Domain%20of%20Definition%20of%20Function%202%20from%20Exercise%204.png).

## Run and verified output

```bash
python "03-numerical-and-scientific/Applied Numerical Methods in Calculus and Algebra/Exercise 1_Norms (L1 and L2).py"
python "03-numerical-and-scientific/Applied Numerical Methods in Calculus and Algebra/Exercise 2_Gradient Descent.py"
python "03-numerical-and-scientific/Applied Numerical Methods in Calculus and Algebra/Exercise 3_Level Surfaces and Tangent Planes.py"
python "03-numerical-and-scientific/Applied Numerical Methods in Calculus and Algebra/Exercise 4_Domain of Functions.py"
```

All four scripts ran locally with Python 3.12 (`MPLBACKEND=Agg`, `rc=0`). Exercise 2 printed iterations 1–8 starting from `(3.0, 5.0)`:

```text
Iteration 1: x=2.4000, y=3.6000, f(x,y)=27.6000
Iteration 8: x=0.6916, y=-0.1235, f(x,y)=0.4979
```

Requires `numpy` and `matplotlib`.

[← Back to 03-numerical-and-scientific](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Quatre scripts Python (`numpy`, `matplotlib`) illustrant des exercices de calcul différentiel et d'algèbre :

- [`Exercise 1_Norms (L1 and L2).py`](./Exercise%201_Norms%20(L1%20and%20L2).py) : boules de rayon `1` et `1.5` pour les normes `L2` (cercles) et `L1` (losanges) avec segment radial à 45° propre à chaque norme.
- [`Exercise 2_Gradient Descent.py`](./Exercise%202_Gradient%20Descent.py) : surface et isothermes de `f(x, y) = (x+y)(y+1)`, descente de gradient de `(3.0, 5.0)` (`learning_rate = 0.1`, 8 itérations, jusqu'à `x=0.6916, y=-0.1235, f=0.4979`).
- [`Exercise 3_Level Surfaces and Tangent Planes.py`](./Exercise%203_Level%20Surfaces%20and%20Tangent%20Planes.py) : surface `x² + y² + z³ = 10` et plan tangent en `B(3, 0, 1)` (`z = -2x + 7`).
- [`Exercise 4_Domain of Functions.py`](./Exercise%204_Domain%20of%20Functions.py) : domaines de `sqrt(1 - (x²+y²))` et `ln(y)/sqrt(x²+y²-1)`.

Les quatre scripts s'exécutent localement sans erreur (`MPLBACKEND=Agg`, `rc=0`) et les 7 figures PNG correspondantes sont présentes dans le dossier.
