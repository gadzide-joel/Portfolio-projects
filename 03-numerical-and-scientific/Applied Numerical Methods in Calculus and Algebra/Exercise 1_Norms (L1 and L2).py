"""
Project: Norms_L1_L2_Visualization
Exercise 1: Norms (L1 and L2)

Goal: Visualize the unit balls (spheres) defined by the Euclidean (L2) and Manhattan (L1) norms in 2D.
The L2 norm results in a circle, and the L1 norm results in a diamond shape.
"""

# ------------------------
# EXERCISE 1
# ------------------------


import numpy as np
import matplotlib.pyplot as plt

# Create a figure with two subplots
plt.figure(figsize=(10, 5))

# ---------------------------
# Euclidean Norm (L2) - Circle
# ---------------------------
plt.subplot(1, 2, 1)  # 1 row, 2 columns, 1st graph

# Unit circle (radius 1) and circle of radius 1.5, sampled on 361 angles
angles = np.linspace(0, 2 * np.pi, 361)
x1, y1 = np.cos(angles), np.sin(angles)
x2, y2 = 1.5 * x1, 1.5 * y1

# Display the circles
plt.plot(x1, y1, label="Unit Sphere ($L_2$ norm)")
plt.plot(x2, y2, label="Sphere radius 1.5 ($L_2$ norm)")

# Straight trajectory between the two spheres (45° ray: radius 1 and 1.5)
sqrt2_inv = 1 / np.sqrt(2)
plt.plot([sqrt2_inv, 1.5 * sqrt2_inv], [sqrt2_inv, 1.5 * sqrt2_inv], 'r--', label="Radial Trajectory")

plt.title("Euclidean Norm ($L_2$)")
plt.axis('equal')
plt.grid(True)
plt.legend()

# --------------------------
# Manhattan Norm (L1) - Diamond
# --------------------------
plt.subplot(1, 2, 2)  # 1 row, 2 columns, 2nd graph

# Define the unit ball for L1: |x| + |y| = 1
# Vertices: (1, 0), (0, 1), (-1, 0), (0, -1)
x_l1 = [1, 0, -1, 0, 1]
y_l1 = [0, 1, 0, -1, 0]
plt.plot(x_l1, y_l1, 'b-', label="Unit Ball ($L_1$ norm)")

# Define the ball for L1 with radius 1.5: |x| + |y| = 1.5
x_l1_1_5 = [1.5, 0, -1.5, 0, 1.5]
y_l1_1_5 = [0, 1.5, 0, -1.5, 0]
plt.plot(x_l1_1_5, y_l1_1_5, 'g-', label="Ball radius 1.5 ($L_1$ norm)")

# Same 45° ray, but here the L1 radii are |x|+|y| = 1 at (0.5, 0.5) and 1.5 at (0.75, 0.75):
# reusing the L2 points would start outside both diamonds.
plt.plot([0.5, 0.75], [0.5, 0.75], 'r--', label="Radial Trajectory")

plt.title("Manhattan Norm ($L_1$)")
plt.axis('equal')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()