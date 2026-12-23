# C Linked List Operations

This C project implements fundamental and advanced singly linked list operations with an interactive console menu and robust memory management. It was developed as part of my core programming coursework at École Polytechnique de Lomé.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Data Structure:** Defined in `linkedlist.h` as `struct Node` containing an integer `value` and a pointer `next`.
- **Modular Codebase:** Split across `main.c` (menu loop), `linkedlist.c` (algorithm implementations), and `linkedlist.h` (declarations).
- **Safe Input Handling:** `readInt` safely reads integers and flushes invalid lines (`getchar()`) to prevent infinite loops on bad input.
- **Core Operations:**
  - Creation (`buildList`), traversal (`displayList`), length calculation (`getListLength`), and full memory cleanup (`freeList`).
  - Insertions: at head, at tail, at a 1-based position, and in sorted order (`insertInSortedOrder`).
  - Deletions: at head, at tail, and at a specific position.
  - Advanced utilities: linear search (`searchNode`), value-swapping Bubble Sort (`sortList`), and duplicate removal (`removeDuplicates`).

## Compilation and Execution

```bash
# To compile (requires gcc)
gcc -std=c11 main.c linkedlist.c -o linked_list.exe

# To run
./linked_list.exe
```

*Local environment note:* `gcc` is not installed on this local machine, so the source code is provided for compilation.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce projet en langage C implémente les opérations fondamentales et avancées sur les listes chaînées simples avec un menu interactif et une gestion rigoureuse de la mémoire.

- Organisation modulaire : `main.c` (menu), `linkedlist.c` (implémentation) et `linkedlist.h` (structures et prototypes).
- Robustesse : fonction `readInt` avec purge de tampon pour contrer les saisies non numériques.
- Opérations prises en charge : construction, affichage, calcul de longueur, insertions (tête, queue, position, ordre trié), suppressions, recherche, tri à bulles par échange de valeurs, suppression des doublons et libération mémoire (`freeList`).
- Compilation : `gcc -std=c11 main.c linkedlist.c -o linked_list.exe`. Compilateur `gcc` absent de la machine locale (code source intégralement disponible).
