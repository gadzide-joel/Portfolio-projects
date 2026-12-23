"""Extrait de : Calcul différentiel - Jupyter Notebook.pdf"""
import sys

from tabulate import tabulate

# La console Windows (cp1252) ne sait pas encoder les caractères du tableau fancy_grid.
sys.stdout.reconfigure(encoding="utf-8")

def afficher_tableau(x_labels, x_vals, conclusion):
    f_x = [(3 * val**2 - 4) / (val**2 - 1) for val in x_vals]
    table = [["x", *x_labels], ["f(x)", *f_x]]
    print(tabulate(table, headers="firstrow", tablefmt="fancy_grid"))
    print(conclusion)

afficher_tableau(["10^2", "10^3", "10^4", "10^6"], [10**2, 10**3, 10**4, 10**6], "Lorsque x -> +oo, f tend vers 3")
afficher_tableau(["-10^2", "-10^3", "-10^4", "-10^6"], [-10**2, -10**3, -10**4, -10**6], "Lorsque x -> -oo, f tend vers 3")
afficher_tableau(
    ["-(1+10^-2)", "-(1+10^-3)", "-(1+10^-4)", "-(1+10^-6)"],
    [-(1 + 10**(-2)), -(1 + 10**(-3)), -(1 + 10**(-4)), -(1 + 10**(-6))],
    "Lorsque x -> -1-, f tend vers -oo"
)
afficher_tableau(
    ["-1+10^-6", "-1+10^-4", "-1+10^-3", "-1+10^-2"],
    [-1 + 10**(-6), -1 + 10**(-4), -1 + 10**(-3), -1 + 10**(-2)],
    "Lorsque x -> -1+, f tend vers +oo"
)
