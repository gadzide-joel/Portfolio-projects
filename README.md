# Portfolio — Komi Joël Gadzide

I'm a final-year Electrical Engineering student at **École Polytechnique de Lomé (Togo)** building embedded systems, applied machine learning models, and scientific computing tools. This repository gathers the hands-on code behind my coursework, self-directed projects, and international certifications — kept intact without hiding the learning curve.

## What's inside

* **[`01-embedded-iot/`](./01-embedded-iot/)** — Microcontroller and hardware-interfacing labs (Arduino alternating LED patterns and serial control). *Next additions queued: the complete ESP32 temperature alarm with Wokwi simulation, and Siemens S7-1200 / TIA Portal documentation.*
* **[`02-ml-and-data/`](./02-ml-and-data/)** — All five projects from the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification (300 h): a CNN image classifier, a Keras regression model, an SMS spam detector, a KNN book recommender, and a Rock Paper Scissors agent whose test suite beats all four bots (87.5%–100% win rate).
* **[`03-numerical-and-scientific/`](./03-numerical-and-scientific/)** — Applied math and engineering scripts in Python (`SymPy`, `NumPy`, `Matplotlib`): kinematics and arc length, four-bar linkage analysis, gradient descent, differential calculus, level surfaces, and linear system solving.
* **[`04-software-engineering/`](./04-software-engineering/)** — Core algorithms and structured programming in Python, C, C++, and Java: shortest-path routing with Dijkstra (including `--test` verification), graph adjacency checking, linked lists, hospital management, banking CLI with strict input validation, library OOP design, store inventory, and movie recommendations.
* **[`05-archive-exercises/`](./05-archive-exercises/)** — Earlier practice builds kept for completeness: Pygame runner, Tkinter Tic-Tac-Toe, C++/C console utilities, Java OOP battle game, responsive HTML/CSS plant store page, and a Cisco Packet Tracer wireless lab.
* **[`CERTIFICATIONS/`](./CERTIFICATIONS/)** — Verified PDF certificates from Duke University, University of Illinois, University of Michigan, UC Irvine, EDUCBA, freeCodeCamp, Ashinaga, and Internet Society Togo.

## Highlights worth opening first

| Project | Stack | Why look at it |
| --- | --- | --- |
| [`05-rock-paper-scissors`](./02-ml-and-data/05-rock-paper-scissors/) | Python | Pattern-tracking agent; passes all 5 automated tests (87.5% to 100% win rate against the 4 bots). |
| [`Dijkstra - Shortest Path Determination`](./04-software-engineering/Dijkstra%20-%20Shortest%20Path%20Determination/) | Python | Clean shortest-path solver with built-in `--test` self-check on tied minimum-cost paths. |
| [`Banking Management System`](./04-software-engineering/Banking%20Management%20System/) | C++ | Hardened CLI input handling (`readNumber`), transfer rules, and file persistence. |
| [`Applied Numerical Methods and Kinematic Analysis`](./03-numerical-and-scientific/Applied%20Numerical%20Methods%20and%20Kinematic%20Analysis/) | Python, Matplotlib | Real engineering kinematics plotted and checked numerically. |

*(For my dedicated energy/IoT analytics platform, see [`VoltSense-Analytics`](https://github.com/gadzide-joel/VoltSense-Analytics).)*

## Quick start

```bash
# Run the Rock Paper Scissors unit tests
python 02-ml-and-data/05-rock-paper-scissors/main.py

# Run Dijkstra with self-test and sample graph
cd "04-software-engineering/Dijkstra - Shortest Path Determination"
python "code python.py" --test
python "code python.py"
```

---

## Version française

Je suis étudiant en fin de cycle Génie Électrique à l'**École Polytechnique de Lomé (Togo)**. Ce dépôt rassemble mes travaux pratiques, projets personnels et preuves de certifications en systèmes embarqués, machine learning appliqué et calcul scientifique — organisés proprement sans effacer mon parcours d'apprentissage.

* **[`01-embedded-iot/`](./01-embedded-iot/)** : exercices Arduino (chenillards alternés et commande série). *Prochain ajout prévu : le projet complet d'alarme thermique ESP32 avec simulation Wokwi et la documentation automate Siemens S7-1200.*
* **[`02-ml-and-data/`](./02-ml-and-data/)** : les 5 projets de la certification freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) (classification d'images par CNN, régression de coûts médicaux, détection de spam SMS, recommandation KNN, et agent Pierre-Feuille-Ciseaux validé 5/5).
* **[`03-numerical-and-scientific/`](./03-numerical-and-scientific/)** : scripts Python (`SymPy`, `NumPy`, `Matplotlib`) de cinématique, descente de gradient, calcul différentiel et algèbre linéaire.
* **[`04-software-engineering/`](./04-software-engineering/)** : algorithmique et programmation structurée en Python, C, C++ et Java (Dijkstra avec `--test`, graphes, listes chaînées, gestion hospitalière, banque CLI, bibliothèque Java, boutique et recommandation de films).
* **[`05-archive-exercises/`](./05-archive-exercises/)** : premiers exercices conservés en archive (Pygame, Tkinter, calculatrice et Snake C++, gestion de notes C, jeu Pokemon Java, page web HTML/CSS et TP Cisco Packet Tracer).
* **[`CERTIFICATIONS/`](./CERTIFICATIONS/)** : attestations PDF vérifiables (Duke, Illinois, Michigan, UC Irvine, EDUCBA, freeCodeCamp, Ashinaga, Internet Society Togo).

*(Mon projet principal d'analyse énergétique est disponible dans un dépôt dédié : [`VoltSense-Analytics`](https://github.com/gadzide-joel/VoltSense-Analytics).)*
