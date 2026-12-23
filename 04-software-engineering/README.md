# Software Engineering & Algorithms

This folder gathers structured programming, data-structure, and OOP exercises written in Python, C, C++, and Java. Each subfolder holds the source code, project files where applicable (Code::Blocks `.cbp` or NetBeans `build.xml`), and sample inputs or outputs.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Projects

| Project | Language | Core files | Local check |
| --- | --- | --- | --- |
| [Dijkstra - Shortest Path Determination](./Dijkstra%20-%20Shortest%20Path%20Determination/readme.md) | Python | `code python.py`, `graph.txt` | Verified: `--test` passed and sample table printed. |
| [Graph Representation and Adjacency Checking](./Graph%20Representation%20and%20Adjacency%20Checking/readme.md) | Python | `code.py`, `graph.txt`, `Trace.txt` | Verified with piped queries (`1 0`, `1 1`, `-1`). |
| [Banking Management System](./Banking%20Management%20System/readme.md) | C++11 | `Banking Managment System.cpp`, `bank_data.txt` | Not compiled locally (`g++` missing). |
| [C Linked List Operations](./C%20Linked%20List%20Operations/readme.md) | C | `main.c`, `linkedlist.c`, `linkedlist.h` | Not compiled locally (`gcc` missing). |
| [Hospital Management System](./Hospital%20Management%20System/Readme.md) | C11 | `main.c`, `hospital.h`, `patient.c`, `doctor.c`, `appointment.c`, `utils.c` | Not compiled locally (`gcc` missing). |
| [Java Store Project](./Java%20Store%20Project/readme.md) | Java | `src/store/project/Item.java`, `Store.java` | Not compiled locally (`javac`/`java` missing). |
| [Movie Recommendation Project](./Movie%20Recommendation%20Project/readme.md) | Java | `src/movie/recommendation/project/Film.java`, `Cinema.java`, `main.java` | Not compiled locally (`javac`/`java` missing). |
| [OOP Library Management System](./OOP%20Library%20Management%20System/readme.md) | Java | `src/oop/library/management/system/Author.java`, `Book.java`, `LibraryManager.java`, `Main.java` | Not compiled locally (`javac`/`java` missing). |

## Local toolchain limits

Only Python 3.12 is installed on this machine; `gcc`, `g++`, `javac`, and `java` are not available here. Existing Code::Blocks/NetBeans build artifacts (`bin/`, `obj/`, `build/`) come from earlier IDE builds and were not rebuilt in this pass.

[← Back to portfolio root](../README.md)

---

## Version française

Ce dossier regroupe mes exercices d'algorithmique, de structures de données et de programmation orientée objet en Python, C, C++ et Java :

- **Python** (testés localement) : [Dijkstra](./Dijkstra%20-%20Shortest%20Path%20Determination/readme.md) (`--test` validé) et [représentation de graphes](./Graph%20Representation%20and%20Adjacency%20Checking/readme.md) (liste et matrice d'adjacence).
- **C / C++** (non recompilés ici, `gcc` et `g++` absents) : [système bancaire C++](./Banking%20Management%20System/readme.md), [liste chaînée C](./C%20Linked%20List%20Operations/readme.md) et [gestion hospitalière C](./Hospital%20Management%20System/Readme.md).
- **Java** (non recompilés ici, `javac` et `java` absents) : [gestion de stock](./Java%20Store%20Project/readme.md), [recommandation de films](./Movie%20Recommendation%20Project/readme.md) et [bibliothèque OOP](./OOP%20Library%20Management%20System/readme.md).
