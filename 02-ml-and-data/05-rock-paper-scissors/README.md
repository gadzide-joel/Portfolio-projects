# 05 — Rock Paper Scissors Agent

This Python project implements a rule-based, pattern-tracking Rock Paper Scissors agent designed to beat all four benchmark bots (`quincy`, `abbey`, `kris`, and `mrugesh`) at least 60% of the time over 1000 rounds. It is the fifth project of the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification ([PDF certificate](../../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- [`RPS.py`](./RPS.py): defines `player(prev_play, opponent_history=[], my_history=[], play_order=[...])`. State resets when `prev_play` is empty. On the first round it returns `'S'`, then dispatches across four branches:
  - `is_quincy(opp_hist)` checks the fixed 5-move cycle `["R", "R", "P", "P", "S"]` and counters the next move.
  - `is_kris(opp_hist, my_hist)` detects a bot that always counters our previous play and responds with `counter2[my_history[-1]]`.
  - When `opponent_history[0] == 'R'`, it targets `mrugesh` by countering his reaction to our most frequent move in the last 10 plays.
  - Otherwise it tracks our own 2-move transitions in `play_order[0]` to anticipate `abbey` and double-counter her predicted move.
- [`RPS_game.py`](./RPS_game.py): unmodified freeCodeCamp match runner (`play`) and bots (`quincy`, `mrugesh`, `kris`, `abbey`, `human`, `random_player`).
- [`test_module.py`](./test_module.py): 5 `unittest` checks — win rate `>= 60%` over 1000 games against each of the four bots, plus `test_quincy_cycles_through_pattern`.
- [`main.py`](./main.py): entrypoint calling `unittest.main(module='test_module', exit=False)`.
- [`pyproject.toml`](./pyproject.toml) / [`uv.lock`](./uv.lock): standard project template (`requires-python = ">=3.11"`, no external dependencies; note `authors` in `pyproject.toml` still holds the default template placeholder).

## Run and verified output

```bash
python 02-ml-and-data/05-rock-paper-scissors/main.py
```

Executed locally with Python 3.12 (0 external dependencies required):

```text
Ran 5 tests in 0.988s — OK
abbey:   780 W / 111 L / 109 T  (87.54% win rate)
kris:    999 W /   0 L /   1 T  (100.0% win rate)
mrugesh: 998 W /   2 L /   0 T  (99.8% win rate)
quincy:  999 W /   1 L /   0 T  (99.9% win rate)
```

[← Back to 02-ml-and-data](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet implémente un agent Pierre-Feuille-Ciseaux (`RPS.py`) capable de battre les quatre bots de référence de la certification freeCodeCamp *Machine Learning with Python* au-delà de 60 % sur 1000 manches.

- `player` dans [`RPS.py`](./RPS.py) réinitialise son historique quand `prev_play` est vide, puis identifie l'adversaire : cycle fixe pour `quincy` (`is_quincy`), contre systématique du dernier coup pour `kris` (`is_kris`), fréquence sur les 10 derniers coups pour `mrugesh`, et table de transitions de paires (`play_order`) pour `abbey`.
- Commande exécutée localement : `python 02-ml-and-data/05-rock-paper-scissors/main.py` (bibliothèque standard uniquement) — 5/5 tests `OK` (`abbey` 87,54 %, `kris` 100,0 %, `mrugesh` 99,8 %, `quincy` 99,9 %).
