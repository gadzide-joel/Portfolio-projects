# Advanced Scientific Calculator

This C++ archive project implements a scientific calculator parsing mathematical expressions with operator precedence, parentheses, and variable storage.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Expression Parsing:** Tokenizes strings into numbers, operators, functions, and variables, using the Shunting Yard algorithm (`infixToPostfix`) to convert infix expressions to postfix notation.
- **Evaluation:** Evaluates postfix queues using a double stack, supporting basic operators (+, -, *, /, %, ^) and scientific functions (sin, cos, tan, log, ln, sqrt, abs, exp). Degrees-to-radians conversion is applied inside trigonometric functions.
- **Variables & History:** Stores custom variables in a `std::map` (pre-loaded with `pi` and `e`) and tracks calculation history. Includes basic unit conversion menus (temperature, length, weight).

## Compilation and Execution

```bash
# To compile (requires a C++11 compiler such as g++)
g++ -std=c++11 "Scientific Calculator.cpp" -o calculator.exe

# To run
./calculator.exe
```

*Local environment note:* `g++` is not installed on this local machine, so the source file is provided for compilation.

[← Back to 05-archive-exercises](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Cette calculatrice scientifique en C++ analyse et évalue des expressions mathématiques avec respect des priorités, fonctions scientifiques et gestion de variables.

- Algorithme : conversion infixe-postfixe (Shunting Yard) et évaluation par pile.
- Fonctionnalités : opérations de base, fonctions trigonométriques/logarithmiques, stockage de variables (`std::map`) et conversions d'unités.
- Compilation : `g++ -std=c++11 "Scientific Calculator.cpp` puis `./calculator.exe` (compilateur `g++` absent localement).
