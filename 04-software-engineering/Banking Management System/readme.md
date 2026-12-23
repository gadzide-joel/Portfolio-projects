# Banking Management System

This C++ project implements a robust command-line banking system demonstrating Object-Oriented Programming principles, polymorphic account types, and resilient file persistence. It was developed in October 2025 as part of my software engineering coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Account Hierarchy:** Abstract base class `Account` with derived classes `SavingsAccount` (minimum balance and annual interest calculation), `CheckingAccount` (overdraft limit and transaction fees), and `FixedDepositAccount` (lock-in tenure and maturity interest).
- **Resilient Input Handling:** Custom `readNumber<T>` template function using `cin >> out`, `cin.clear()`, and `cin.ignore()` to safely discard malformed input lines without corrupting the input stream.
- **Data Persistence:** Automatically saves account metadata and balances to `bank_data.txt` upon exit and reloads them on startup via `loadAccountsFromFile()`, skipping corrupted records gracefully.
- **Operations:** Supports account creation, deposits, withdrawals, transfers between accounts, interest crediting, and transactional history logging.

## Compilation and Execution

```bash
# To compile (requires a C++11 compiler such as g++)
g++ -std=c++11 "Banking Managment System.cpp" -o banking_system.exe

# To run
.\banking_system.exe
```

*Local environment note:* `g++` is not installed on this local machine, so the program was not recompiled here, but the source code and prebuilt binary `bin/Debug/Banking Managment System.exe` are included.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet C++ implémente un système bancaire en ligne de commande illustrant la programmation orientée objet, le polymorphisme et la persistance sur fichier. Développé en octobre 2025.

- Architecture orientée objet : classe abstraite `Account` et classes dérivées `SavingsAccount` (intérêts et solde minimum), `CheckingAccount` (découvert et frais de transaction) et `FixedDepositAccount` (compte à terme bloqué).
- Robustesse : fonction modèle `readNumber<T>` pour purger proprement les erreurs de saisie sans bloquer le flux, et sérialisation/désérialisation sur `bank_data.txt`.
- Compilation et exécution : `g++ -std=c++11 "Banking Managment System.cpp" -o banking_system.exe` puis `.\banking_system.exe`. Compilateur `g++` absent de la machine locale (exécutable précompilé et code source présents dans le dépôt).
