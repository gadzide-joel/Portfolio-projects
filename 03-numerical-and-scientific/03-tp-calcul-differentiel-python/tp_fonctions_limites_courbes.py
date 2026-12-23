"""Extrait de : tp de fonction, limite, courbe-Copy2 - Jupyter Notebook.pdf"""
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# --- Partie 1 : f(x) = (3x^2 - 4) / (x^2 - 1) avec SymPy ---
x = sp.Symbol('x')
f_sym = (3 * x**2 - 4) / (x**2 - 1)
sp.plot(f_sym)
sp.plot(f_sym, (x, 1.5, 10))
sp.plot(f_sym, (x, -10, -2))

for vals, label in [
    ([1e2, 1e3, 1e4, 1e6], "limite de f pour x-> +oo tend vers 3"),
    ([-1e2, -1e3, -1e4, -1e6], "limite de f pour x-> -oo tend vers 3"),
    ([-(1 + 1e-2), -(1 + 1e-3), -(1 + 1e-4), -(1 + 1e-6)], "limite de f pour x-> -1- tend vers -oo"),
    ([-1 + 1e-6, -1 + 1e-4, -1 + 1e-3, -1 + 1e-2], "limite de f pour x-> -1+ tend vers +oo"),
    ([1 - 1e-2, 1 - 1e-3, 1 - 1e-4, 1 - 1e-6], "limite de f pour x-> 1- tend vers +oo"),
    ([1 + 1e-2, 1 + 1e-3, 1 + 1e-4, 1 + 1e-6], "limite de f pour x-> 1+ tend vers -oo"),
]:
    print(vals)
    print([f_sym.subs(x, i) for i in vals])
    print(label)

# --- Partie 2 : g(x) = sin(x) / x avec SymPy et NumPy ---
g_sym = sp.sin(x) / x
print("Limite sin(x)/x en 0 :", sp.limit(g_sym, x, 0))

def g_num(val):
    return np.sin(val) / val

x_vals = np.linspace(-10, 10, 100)
plt.plot(x_vals, g_num(x_vals))
plt.title("sin(x) / x sur [-10, 10]")
plt.show()

# --- Partie 3 : h(x) = 1 / x avec SymPy et NumPy ---
h_sym = 1 / x
print("Limite 1/x en 0- :", sp.limit(h_sym, x, 0, '-'))
print("Limite 1/x en 0+ :", sp.limit(h_sym, x, 0, '+'))
