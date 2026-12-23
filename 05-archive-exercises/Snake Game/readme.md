# Console Snake Game

This C++ archive project implements the classic Snake game using console graphics and Windows system APIs.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Architecture & Classes:** Structured around `Snake` (vector of body positions, directional control preventing 180-degree self-turns, movement with optional boundary wrapping), `Food` (random coordinate generation avoiding the snake body), and `SnakeGame` (game loop and console setup).
- **Console Rendering & Timing:** Uses `system("cls")`, hidden console cursor (`SetConsoleCursorInfo`), and precise frame-rate timing (`std::this_thread::sleep_for`) to maintain smooth animation.
- **Input Handling:** Captures real-time keyboard input via `_kbhit()` and `_getch()` from `<conio.h>` for arrow keys, WASD, pause (`P`), and restart (`R`).

## Compilation and Execution

```bash
# To compile (Windows with MinGW g++)
g++ -std=c++17 "snake game.cpp" -o snake_game.exe

# To run
./snake_game.exe
```

*Local environment note:* `g++` is not installed on this local machine, and the code relies on Windows-specific headers (`<conio.h>`, `<windows.h>`), so it is provided as-is.

[← Back to 05-archive-exercises](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce jeu du Serpent en C++ s'exécute directement dans la console Windows.

- Implémentation : classes `Snake`, `Food` et `SnakeGame`, gestion du corps par vecteur, détection des collisions et affichage textuel avec effacement d'écran (`system("cls")`).
- Contrôles : lecture non bloquante du clavier via `<conio.h>` (`_kbhit` / `_getch`).
- Compilation : `g++ -std=c++17 "snake game.cpp" -o snake_game.exe` (nécessite Windows et MinGW; outils absents localement).
