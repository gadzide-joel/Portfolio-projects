# Pokemon Battle System

This Java archive project simulates a simplified Pokémon combat system to practice object-oriented inheritance and polymorphism.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Class Hierarchy:** Abstract base class `Pokemon` (defining attributes `name`, `hp`, `atk`, `isDead()`, and shared damage calculation `dealDamage`) with concrete subclasses `PokemonFire`, `PokemonWater`, `PokemonPlant`, and `PokemonNormal`.
- **Type Effectiveness (Polymorphism):** Each subclass overrides the overloaded `attack(PokemonX p)` methods to apply type-specific damage multipliers (2.0x for super effective, 0.5x for not very effective, 1.0x for neutral).
- **State Validation:** Prevents defeated Pokémon (`hp <= 0`) from attacking or being targeted again.

## Compilation and Execution

```bash
# To compile (requires javac)
javac src/pokemon/battle/*.java

# To run
java pokemon.battle.Main
```

*Local environment note:* `javac` and `java` are not installed on this local machine, so the source files are provided as-is.

[← Back to 05-archive-exercises](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet Java en archive simule un système de combat Pokémon pour illustrer l'héritage et le polymorphisme.

- Hiérarchie : classe abstraite `Pokemon` et sous-classes concrètes `PokemonFire`, `PokemonWater`, `PokemonPlant` et `PokemonNormal`.
- Polymorphisme : surcharge des méthodes d'attaque pour appliquer les multiplicateurs de dégâts selon les types.
- Compilation et exécution : `javac src/pokemon/battle/*.java` puis `java pokemon.battle.Main` (outils Java absents de la machine locale).
