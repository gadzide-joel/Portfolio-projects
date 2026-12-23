# OOP Library Management System

This Java project simulates a library management system focusing on object-oriented design, stock tracking, and First-In, First-Out (FIFO) patron reservation queues. It was developed as part of my OOP coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Class Hierarchy:**
  - `Author.java`: Descriptive data class for book creators (name and nationality).
  - `Book.java`: Central entity managing available copy counts (capped at `totalCopies` so returns never create copies out of thin air) and a `Queue<String>` (`reservationQueue`) for patron IDs.
  - `LibraryManager.java`: Central manager holding the `catalog` list and implementing checkout, return, reservation, and inventory reporting logic.
  - `Main.java`: Test harness demonstrating the workflow.
- **Business Logic:**
  - Borrowing decrements `availableCopies` and fails if stock is zero.
  - Returns increment `availableCopies` (up to `totalCopies`) and automatically polls the next patron from the reservation queue (`processNextReservation()`), notifying staff.
  - Inventory reporting (`displayInventoryStatus`) summarizes total distinct titles, available copies, out-of-stock items, and active reservations.

## Compilation and Execution

```bash
# To compile (requires javac)
javac src/oop/library/management/system/*.java

# To run
java oop.library.management.system.Main
```

*Local environment note:* `javac` and `java` are not installed on this local machine, so the source files are provided as-is.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet Java simule un système de gestion de bibliothèque mettant en œuvre l'orientation objet, le suivi des stocks et une file d'attente FIFO (`Queue`) pour les réservations.

- Classes : `Author.java`, `Book.java` (gestion des exemplaires et file de réservation), `LibraryManager.java` (catalogue et logique de prêt/retour) et `Main.java` (scénario de test).
- Logique métiers : les emprunts décrémentent le stock, les retours l'incrémentent (dans la limite du stock initial) et activent automatiquement le prochain client en attente dans la file de réservation.
- Compilation et exécution : `javac src/oop/library/management/system/*.java` puis `java oop.library.management.system.Main`. Outils Java absents de la machine locale (code source fourni).
