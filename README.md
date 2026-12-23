# Portfolio — GADZIDE Komi Joël

Technical portfolio grouped by discipline, with the corresponding certificates.
Portfolio technique regroupé par discipline, avec les certificats correspondants.

## Structure

| Folder | Contents | Contenu |
| --- | --- | --- |
| [`01-embedded-iot/`](01-embedded-iot/) | 2 Arduino projects (alternating LED patterns, serial LED control). Reserved slots for the ESP32 temperature alarm and the TIA Portal S7-1200 work. | 2 projets Arduino ; emplacements réservés pour l'alarme ESP32 et le TIA Portal S7-1200. |
| [`02-ml-and-data/`](02-ml-and-data/) | 5 freeCodeCamp labs: cat/dog CNN, health-costs regression, SMS spam classifier, book recommender (k-NN), Rock-Paper-Scissors agent. | 5 laboratoires freeCodeCamp : CNN chats/chiens, régression des coûts de santé, classifieur SMS, recommandation k-NN, agent Pierre-Feuille-Ciseaux. |
| [`03-numerical-and-scientific/`](03-numerical-and-scientific/) | Kinematics and arc length, numerical methods, multivariable visualisation, 2 notebooks (numerical analysis, SymPy matrices), differential calculus TP. | Cinématique et longueur d'arc, méthodes numériques, visualisation multivariable, 2 notebooks, TP calcul différentiel. |
| [`04-software-engineering/`](04-software-engineering/) | Dijkstra shortest path, graph representation, hospital management (C), C linked list, banking system (C++), library management (Java), movie recommendation (Java), store inventory (Java). | Plus court chemin de Dijkstra, représentation de graphes, gestion hospitalière, liste chaînée C, banque C++, bibliothèque Java, recommandation de films Java, inventaire de magasin Java. |
| [`05-archive-exercises/`](05-archive-exercises/) | Course exercises kept for reference: student grades (C), scientific calculator (C++), Snake (C++), Pokemon battle (Java), endless car runner (Pygame), Tic-Tac-Toe (Tkinter), plant store landing page (HTML/CSS), Packet Tracer network. | Exercices de cours conservés pour référence : notes d'étudiant, calculatrice, Snake, Pokémon, voiture illimitée, Tic-Tac-Toe, page vitrine HTML/CSS, réseau Packet Tracer. |
| [`CERTIFICATIONS/`](CERTIFICATIONS/) | 11 certificates as PDF + consolidated portfolio. | 11 certificats en PDF + portfolio consolidé. |

## Certifications

Publicly checkable / Vérifiable publiquement :

- freeCodeCamp — Machine Learning with Python : <https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7>

| Certificate | Issuer | PDF |
| --- | --- | --- |
| Programming Fundamentals | Duke University | [PDF](CERTIFICATIONS/Programming%20Fundamentals_DUKE%20UNIVERSITY.pdf) |
| Programming Foundations with JavaScript, HTML and CSS | Duke University | [PDF](CERTIFICATIONS/Programming%20Foundations%20with%20JavaScript%2C%20HTML_DUKE%20UNIVERSITY.pdf) |
| Java Programming: Solving Problems with Software | Duke University | [PDF](CERTIFICATIONS/Java%20Programming%20Solving%20Problems%20with%20Software_DUKE%20UNIVERSITY.pdf) |
| Programming for Everybody (Python) | University of Michigan | [PDF](CERTIFICATIONS/Certificate%20of%20UNIVERSITE%20OF%20MICHIGAN%20in%20Programming%20for%20Everybody_COURSERA_GADZIDE%20Komi%20Jo%C3%ABl.pdf) |
| The Arduino Platform and C Programming | UC Irvine | [PDF](CERTIFICATIONS/Certificate%20of%20The%20Arduino%20Platform%20and%20C%20Programming_UC%20Irvine%20%28Coursera%29.pdf) |
| Introduction to the Internet of Things and Embedded Systems | UC Irvine | [PDF](CERTIFICATIONS/Introduction%20to%20the%20Internet%20of%20Things%20and%20Embedded%20Systems_University%20of%20California%2C%20Irvine.pdf) |
| Object-oriented data structures in C++ | University of Illinois | [PDF](CERTIFICATIONS/Oriented%20Object%20data%20structure%20in%20C%2B%2B_ILLINOIS%20UNIVERSITY.pdf) |
| Mastering Python Sequences and Strings | EDUCBA | [PDF](CERTIFICATIONS/Certificate%20of%20Mastering%20Python%20Sequences%20and%20String_COURSERA_EDUCBA_GADZIDE%20Komi%20Jo%C3%ABl.pdf) |
| Machine Learning with Python | freeCodeCamp | [PDF](CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf) |
| Certificate of merit — leadership | Ashinaga | [PDF](CERTIFICATIONS/Certificat_merite_Certificate_of_merit_ASHINAGA_Komi_Joel_Gadzid.pdf) |
| Participation certificate — digital inclusion | Internet Society Togo | [PDF](CERTIFICATIONS/CERTIFICAT_DE_PARTICIPATION_CERTIFICATE_OF_PARTICIPATION_ISOC_GAD.pdf) |

Consolidated portfolio (11 certificates) : [PDF](CERTIFICATIONS/Technical%20International%20Certifications%20Portfolio%20-%20GADZIDE%20Komi%20Jo%C3%ABl.pdf)

## Running the projects

```bash
# Python (3.12)
cd 04-software-engineering/"Dijkstra - Shortest Path Determination"
python "code python.py" --test      # self-test on a known graph
python "code python.py"             # run on graph.txt

cd ../../02-ml-and-data/05-rock-paper-scissors
python main.py                      # unit tests for the RPS agent
```

C and C++ projects are Code::Blocks projects: `g++ -std=c++17 <main file>` or open the `.cbp`.
Java projects are NetBeans projects: `javac -d out src/*.java`, or open `build.xml`.

Python dependencies for the numerical folder: `numpy`, `matplotlib`, `scipy`, `sympy`, `pygame`.
