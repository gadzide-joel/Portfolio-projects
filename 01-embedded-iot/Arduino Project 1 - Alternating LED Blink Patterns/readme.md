# Arduino Project 1 — Alternating LED Blink Patterns

This sketch alternates fast and slow blink sequences on the Arduino onboard LED (pin 13) to practice digital output control and basic timing loops. It was submitted as [`Module 3 Peer Review.txt`](./Module%203%20Peer%20Review.txt) for the UC Irvine Coursera course [The Arduino Platform and C Programming](../../CERTIFICATIONS/Certificate%20of%20The%20Arduino%20Platform%20and%20C%20Programming_UC%20Irvine%20(Coursera).pdf) (October 2025).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **File:** [`Module 3 Peer Review.txt`](./Module%203%20Peer%20Review.txt) (plain-text Arduino C/C++ sketch).
- **Helper function:** `blinkOnce(int high_ms, int low_ms)` drives `ledPin = 13` `HIGH` for `high_ms` ms, then `LOW` for `low_ms` ms using `digitalWrite` and `delay`.
- **Setup:** `setup()` configures pin 13 as `OUTPUT`.
- **Loop:** `loop()` runs 5 fast cycles (`FAST_HIGH = 500`, `FAST_LOW = 500` — 1 s period) followed by 5 slow cycles (`SLOW_HIGH = 2000`, `SLOW_LOW = 2000` — 4 s period), then repeats continuously.
- **Hardware:** Uses only the onboard LED on pin 13; no external components are needed.

## Running and limits

No Arduino toolchain (`arduino-cli`), board, or simulator is installed in this environment, so the sketch was not compiled or flashed here. To test it:

1. Copy the contents of [`Module 3 Peer Review.txt`](./Module%203%20Peer%20Review.txt) into a `.ino` file (for example `blink_patterns.ino`).
2. Open it in the Arduino IDE (or paste it into a Wokwi Uno simulation), select the board and port, and upload.

[← Back to 01-embedded-iot](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce programme alterne des séquences de clignotement rapides et lentes sur la LED intégrée d'une carte Arduino (`pin 13`) afin de pratiquer les sorties numériques et la temporisation. Il correspond au fichier [`Module 3 Peer Review.txt`](./Module%203%20Peer%20Review.txt) remis dans le cadre du cours Coursera UC Irvine *The Arduino Platform and C Programming* (octobre 2025).

- `blinkOnce(high_ms, low_ms)` exécute un cycle `HIGH`/`LOW` sur `ledPin = 13`.
- `loop()` enchaîne 5 cycles rapides (`500 ms` ON / `500 ms` OFF) puis 5 cycles lents (`2000 ms` ON / `2000 ms` OFF).
- Aucun outil Arduino (`arduino-cli`) ni carte n'est disponible localement : le sketch n'a pas été compilé ici ; il suffit de copier le `.txt` dans un fichier `.ino` sous l'Arduino IDE ou Wokwi pour l'exécuter.
