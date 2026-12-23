# Tic-Tac-Toe (Tkinter GUI)

This Python archive project implements a GUI Tic-Tac-Toe game pitting a human player against an adjustable AI opponent using Tkinter.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **GUI Setup:** Built with Python's standard `tkinter` library as a 3x3 grid of buttons with status labels and a reset button.
- **Adjustable AI Difficulty:** Governed by `DIFFICULTY_LEVEL` ('EASY', 'MEDIUM', 'HARD') which sets the probability of making a random mistake (`DIFFICULTY_CHANCE`).
- **Hybrid AI Logic:** When making an optimal move, the computer checks for an immediate win for 'O', blocks an immediate win for 'X', or falls back to a priority heuristic (Center > Corners > Sides). Moves are scheduled with a slight delay (`root.after`) for visibility.

## Running

```bash
python "05-archive-exercises/Tic Tac Toe GUI Game with Tkinter/main.py"
```

Requires Python with `tkinter` (available in standard library). Opens an interactive desktop GUI window.

[← Back to 05-archive-exercises](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce jeu du Morpion (Tic-Tac-Toe) avec interface graphique Tkinter oppose un joueur humain à une intelligence artificielle à difficulté réglable.

- Interface : grille 3x3 de boutons `tkinter` et étiquette de statut.
- Intelligence artificielle : stratégie hybride (recherche de victoire, blocage, heuristique de position) modulée par un facteur d'erreur aléatoire selon le niveau choisi.
- Exécution : `python "05-archive-exercises/Tic Tac Toe GUI Game with Tkinter/main.py"` (nécessite Tkinter).
