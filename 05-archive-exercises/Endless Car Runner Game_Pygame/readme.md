# Endless Car Runner Game (Pygame)

This Python game is an archive project demonstrating object-oriented sprite design, coordinate-based scrolling, and collision handling using Pygame.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Object-Oriented Sprites:** Defines `Vehicle` (base class handling image scaling to a 45px target width and collision rects) and `PlayerVehicle` (loading `images/car.png`). Enemy vehicles are spawned across three lanes (`LEFT_LANE_X = 150`, `CENTER_LANE_X = 250`, `RIGHT_LANE_X = 350`).
- **Scrolling & Difficulty:** Implements an infinite road scroll effect by wrapping `lane_marker_move_y` modulo `MARKER_HEIGHT * 2`. Game speed increases by `1` every 5 points scored.
- **Collision & State Management:** Checks for head-on collisions (`pygame.sprite.spritecollide`) and side-swipes during lane changes, displaying `crash.png` and entering a pause/replay loop (`while gameover`) waiting for `Y` or `N`.

## Running and Limits

```bash
python "05-archive-exercises/Endless Car Runner Game_Pygame/main.py"
```

Requires `pygame` (`pip install pygame`) and image assets in the `images/` folder. It opens an interactive Pygame desktop window.

[← Back to 05-archive-exercises](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce jeu de course développé avec Python et Pygame est conservé en archive pour illustrer la gestion de sprites et de collisions.

- Architecture orientée objet : classes `Vehicle` et `PlayerVehicle`, gestion de 3 voies de circulation et redimensionnement d'images.
- Défilement et difficulté : effet de route infinie par modulo et accélération de la vitesse tous les 5 points.
- Gestion des collisions frontales et latérales, affichage de l'image de crash et boucle de pause en fin de partie.
- Exécution : `python "05-archive-exercises/Endless Car Runner Game_Pygame/main.py"` (nécessite le module `pygame` et le dossier d'images).
