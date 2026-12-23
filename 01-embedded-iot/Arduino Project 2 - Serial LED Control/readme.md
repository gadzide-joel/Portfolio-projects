# Arduino Project 2 — Serial LED Control

This sketch toggles the Arduino onboard LED (pin 13) using single-character commands received over the UART serial interface. It was submitted as [`Module 4 Peer Review.txt`](./Module%204%20Peer%20Review.txt) for the UC Irvine Coursera course [The Arduino Platform and C Programming](../../CERTIFICATIONS/Certificate%20of%20The%20Arduino%20Platform%20and%20C%20Programming_UC%20Irvine%20(Coursera).pdf) (October 2025).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **File:** [`Module 4 Peer Review.txt`](./Module%204%20Peer%20Review.txt) (plain-text Arduino C/C++ sketch).
- **Initialization:** `setup()` sets `ledPin = 13` as `OUTPUT`, starts serial communication with `Serial.begin(9600)`, and forces the LED `LOW` at startup.
- **Command loop:** `loop()` checks `Serial.available() > 0`, reads one byte into `incomingChar` via `Serial.read()`, sets pin 13 `HIGH` on `'1'`, sets it `LOW` on `'0'`, and ignores all other characters (such as newline characters).

## Running and limits

No Arduino toolchain (`arduino-cli`), board, or simulator is installed in this environment, so the sketch was not compiled or tested here. To run it:

1. Copy [`Module 4 Peer Review.txt`](./Module%204%20Peer%20Review.txt) into a `.ino` file (for example `serial_led.ino`).
2. Upload it with the Arduino IDE (or run it in Wokwi), open the Serial Monitor at `9600` baud, and send `1` or `0`.

[← Back to 01-embedded-iot](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce sketch pilote la LED intégrée d'une carte Arduino (`pin 13`) depuis le port série. Il correspond au fichier [`Module 4 Peer Review.txt`](./Module%204%20Peer%20Review.txt) soumis pour le cours Coursera UC Irvine *The Arduino Platform and C Programming* (octobre 2025).

- `setup()` configure la broche 13 en sortie, ouvre la liaison série à `9600` bauds et force la LED à `LOW`.
- `loop()` lit `Serial.read()` dès que `Serial.available() > 0` : `'1'` allume la LED, `'0'` l'éteint, tout autre caractère est ignoré.
- Limite locale : aucun outil Arduino ni carte n'est installé ici ; pour tester, copier le `.txt` dans un `.ino` et utiliser le Moniteur série à `9600` bauds (Arduino IDE ou Wokwi).
