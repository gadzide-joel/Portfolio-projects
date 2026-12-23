# Embedded & IoT

This folder holds my microcontroller labs completed alongside the UC Irvine Coursera courses [The Arduino Platform and C Programming](../CERTIFICATIONS/Certificate%20of%20The%20Arduino%20Platform%20and%20C%20Programming_UC%20Irvine%20(Coursera).pdf) and [Introduction to the Internet of Things and Embedded Systems](../CERTIFICATIONS/Introduction%20to%20the%20Internet%20of%20Things%20and%20Embedded%20Systems_University%20of%20California,%20Irvine.pdf) (October 2025). The two committed projects are stored as plain-text peer-review submissions (`.txt`) covering digital output timing and serial communication on pin 13.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Contents

| Project | File | Summary | Status |
| --- | --- | --- | --- |
| [Arduino Project 1 - Alternating LED Blink Patterns](./Arduino%20Project%201%20-%20Alternating%20LED%20Blink%20Patterns/readme.md) | `Module 3 Peer Review.txt` | Alternates 5 fast (500 ms) and 5 slow (2000 ms) blinks on the onboard LED (`pin 13`) via `blinkOnce`. | Committed |
| [Arduino Project 2 - Serial LED Control](./Arduino%20Project%202%20-%20Serial%20LED%20Control/readme.md) | `Module 4 Peer Review.txt` | Switches the onboard LED (`pin 13`) on `'1'` and off `'0'` over serial at `9600` baud. | Committed |
| ESP32 temperature alarm | — | Reserved slot mentioned in the root README; no files are committed yet. | Pending |
| Siemens S7-1200 / TIA Portal | — | Reserved slot mentioned in the root README; no files are committed yet. | Pending |

## Running and limits

No Arduino CLI, board, or simulator is installed in this environment, so neither sketch was compiled or uploaded here. To run one, copy the `.txt` contents into a `.ino` file in the Arduino IDE (or Wokwi) and upload it to a board with an onboard LED on pin 13.

[← Back to portfolio root](../README.md)

---

## Version française

Ce dossier regroupe mes travaux pratiques Arduino liés aux cours UC Irvine sur Coursera (octobre 2025). Les deux dépôts présents sont les fichiers texte remis en évaluation par les pairs :

- [Arduino Project 1 - Alternating LED Blink Patterns](./Arduino%20Project%201%20-%20Alternating%20LED%20Blink%20Patterns/readme.md) : 5 clignotements rapides (500 ms) suivis de 5 lents (2000 ms) sur la LED intégrée (`pin 13`).
- [Arduino Project 2 - Serial LED Control](./Arduino%20Project%202%20-%20Serial%20LED%20Control/readme.md) : allumage (`'1'`) et extinction (`'0'`) de la LED intégrée via le moniteur série à `9600` bauds.

Les emplacements ESP32 et Siemens S7-1200 / TIA Portal restent vides pour le moment. Aucune chaîne de compilation Arduino ni carte n'est disponible localement : il faut copier le code `.txt` dans un fichier `.ino` (Arduino IDE ou Wokwi) pour le compiler et le tester.
