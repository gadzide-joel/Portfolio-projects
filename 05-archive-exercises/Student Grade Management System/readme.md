# Student Grade Management System

This C archive project implements a student registration and credit-weighted GPA calculation program in a single console file.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Data Structures:** Uses static arrays (`GradeSystem`, `Student`, `CourseGrade`) supporting up to 1000 students, each holding up to 10 course grades with credits and percentage grades.
- **GPA Calculation:** Converts percentage grades into standard grade points (>=90: 4.0, >=80: 3.0, >=70: 2.0, >=60: 1.0, <60: 0.0) and computes the credit-weighted average: $\text{GPA} = \frac{\sum(\text{grade points} \times \text{credits})}{\sum \text{credits}}$.
- **Input Robustness:** `read_int` and `read_float` check input success and flush trailing buffers (`flush_line()`) to reject malformed input safely.

## Compilation and Execution

```bash
# To compile (requires gcc)
gcc -std=c11 main.c -o grade_manager.exe

# To run
./grade_manager.exe
```

*Local environment note:* `gcc` is not installed on this local machine, so the source file is provided as-is.

[← Back to 05-archive-exercises](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce programme en C gère l'enregistrement d'étudiants et le calcul de leur moyenne générale pondérée (GPA) par crédits.

- Structures : tableaux statiques pour les étudiants et leurs notes de cours.
- Calcul : conversion des pourcentages en points de grade et calcul de la moyenne pondérée.
- Compilation : `gcc -std=c11 main.c -o grade_manager.exe` (compilateur `gcc` absent de la machine locale).
