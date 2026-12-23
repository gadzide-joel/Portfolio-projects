# Movie Recommendation Project

This Java application simulates an interactive cinema and streaming platform manager, offering catalog browsing and recommendation filters based on genres, directors, years, ratings, and user preferences. It was developed as part of my Object-Oriented Programming coursework.

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Technical Implementation

- **Class Architecture:** `Film.java` (data entity holding title, director, year, genre, and rating), `Cinema.java` (central manager handling catalog state, input parsing, and recommendation algorithms; note that the source file is historically named `Cinema.java.java`), and `main.java` (program entry point).
- **Recommendation Engine:** Uses Java Streams (`filter`, `collect`) to filter movies by genre, director, year, or minimum rating (floor threshold). Random selection logic (`printRecommendations`) picks up to 3 non-duplicate films from candidate lists.
- **Robust Input Validation:** `readInt` and `readRating` parse user console input within `try-catch` blocks, rejecting non-numeric entries and out-of-range ratings (0–10) with re-prompts instead of crashing.

## Compilation and Execution

```bash
# To compile (requires javac)
javac src/movie/recommendation/project/*.java

# To run
java movie.recommendation.project.main
```

*Local environment note:* `javac` and `java` are not installed on this local machine, so the source files are provided as-is.

[← Back to 04-software-engineering](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Cette application Java simule un gestionnaire de catalogue de cinéma et de recommandations personnalisées.

- Architecture : `Film.java`, `Cinema.java` (gestionnaire central, contenu dans un fichier nommé historiquement `Cinema.java.java`) et `main.java`.
- Fonctionnalités : filtrage par genre, réalisateur, année, note minimale (via l'API Streams de Java) et sélection aléatoire de suggestions sans doublon.
- Robustesse : validation des saisies utilisateur (gestion des erreurs numériques et des notes entre 0 et 10).
- Compilation et exécution : `javac src/movie/recommendation/project/*.java` puis `java movie.recommendation.project.main`. Outils Java absents de la machine locale (code source fourni).
