# Hospital Management System

This C project implements a menu-driven hospital management system in C11 for handling patient registration, doctor profiles, and appointment scheduling in memory. It was developed as part of structured programming coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Modular Architecture:** Divided into `main.c` (menu flow), `hospital.h` (structures and prototypes), `patient.c` (patient module), `doctor.c` (doctor module), `appointment.c` (appointment module), and `utils.c` (date/time validation and input helpers).
- **Memory Management:** Uses static arrays (`HospitalSystem hospital`) inside the data structures to hold up to 1000 patients, 100 doctors, and 5000 appointments in memory.
- **Robust Input Handling:** `read_int` and `read_choice` check `scanf` return codes and discard invalid input lines to prevent infinite loops. Entries are validated fully before committing to increment counters or allocate IDs.
- **Preloaded Data:** Automatically initializes sample doctors (Cardiology, Pediatrics, Dermatology) on startup.

## Compilation and Execution

```bash
# To compile (requires gcc supporting C11)
gcc -std=c11 -Wall -Wextra *.c -o hospital.exe

# To run
./hospital.exe
```

*Local environment note:* `gcc` is not installed on this local machine, so the source code is provided for compilation.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet en langage C implémente un système de gestion hospitalière en console (C11) pour le suivi des patients, des médecins et des rendez-vous.

- Architecture modulaire : `main.c`, `hospital.h`, `patient.c`, `doctor.c`, `appointment.c` et `utils.c`.
- Structures en mémoire : tableaux statiques gérant jusqu'à 1000 patients, 100 médecins et 5000 rendez-vous.
- Robustesse : validation complète des entrées et des dates/heures (`is_valid_date`, `is_valid_time`) avant toute validation de formulaire.
- Compilation : `gcc -std=c11 -Wall -Wextra *.c -o hospital.exe`. Compilateur `gcc` absent de la machine locale (code source complet disponible).
