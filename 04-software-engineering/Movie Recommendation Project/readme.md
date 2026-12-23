# Java Project: Interactive Movie Recommendation System
This project is an Object-Oriented Programming (OOP) application in Java that simulates a cinema or streaming platform manager. It allows users to browse a catalog of films and receive personalized movie recommendations based on specific criteria.

# Core Architecture
The system is driven by a three-class design:

Film.java: This class is the primary data entity. It holds essential movie attributes such as title, director, year, genre, and a numeric rating.

Cinema.java: This is the central manager (the file carries a historical double extension: `Cinema.java.java`, the class inside is `Cinema`). It maintains the film catalog in an internal List and contains all the operational logic.

main.java: The entry point. It creates the Cinema instance and starts the menu loop.

# Key Functionalities
The Cinema class manages an interactive console menu and implements the following features:

Catalog Initialization: A default list of movies, covering various genres (e.g., Science-Fiction, Drama, Animation), is loaded upon startup.

Full Browsing: Allows the user to display the entire film catalog with all details.

Recommendation Engine: The core feature. From the recommendation menu the user can filter by genre, by director, by release year, by minimum rating (every film rated at or above the entered value), or simply ask for a random film. Each filter prints up to 3 randomly picked, non-duplicate suggestions. Option 7 lets the user search for a film matching an exact preference (title, genre, director, year and rating).

Manual Entry: The user can add a new film to the catalog (title, genre, director, year, rating) with input validation: non-numeric values and ratings outside 0-10 are rejected and re-prompted instead of crashing the program.

User Interface: The application runs via a simple loop, allowing the user to easily navigate between browsing the catalog, requesting recommendations, or exiting the program.