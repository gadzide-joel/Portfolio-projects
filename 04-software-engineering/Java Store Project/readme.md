# Java Store Project

This Java project implements a small-scale inventory management system demonstrating Object-Oriented Programming principles and strict stock safety enforcement. It was developed as part of my Java programming coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Class Structure:** `Item.java` represents individual products with properties such as `reference`, `label`, `availableQuantity`, `safetyStock`, and `allowUnderStock`. `Store.java` acts as the entry point and test harness.
- **Encapsulation & Safety Rules:** Setter methods enforce inventory constraints:
  - Negative quantities are strictly rejected (`availableQuantity < 0`).
  - Stock withdrawals (`deStock`) or quantity setters (`setAvailableQuantity`) are blocked if they cause the stock to fall below `safetyStock`, unless `allowUnderStock` is explicitly set to `true`.
  - Safety stock levels cannot be set higher than the current quantity unless under-stocking is permitted.
- **Operations:** Provides encapsulated `restock(int quantity)` and `deStock(int quantity)` methods that invoke validated setters.

## Compilation and Execution

```bash
# To compile (requires javac)
javac src/store/project/*.java

# To run
java store.project.Store
```

*Local environment note:* `javac` and `java` are not installed on this local machine, so the source files are provided as-is.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet Java implémente un système de gestion de stock illustrant l'encapsulation et les règles de sécurité d'inventaire.

- Classes : `Item.java` (entité article avec contrôle de stock minimal) et `Store.java` (classe principale de test).
- Encapsulation et règles métiers : les méthodes de modification (`setAvailableQuantity`) interdisent les valeurs négatives et bloquent les retraits en dessous du seuil de sécurité (`safetyStock`) sauf si `allowUnderStock` est activé.
- Compilation et exécution : `javac src/store/project/*.java` puis `java store.project.Store`. Outils Java absents de la machine locale (code source fourni).
