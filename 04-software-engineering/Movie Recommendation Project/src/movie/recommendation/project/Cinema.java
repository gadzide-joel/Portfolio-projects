/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package movie.recommendation.project;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.Scanner;
import java.util.stream.Collectors;

// Central manager of the film catalog: browsing, recommendations and manual entry.
// Package-private on purpose: the file is named Cinema.java.java, and a public class
// must live in a file named exactly after it.
class Cinema {
    private final List<Film> films;
    private final List<String> availableGenres;
    private final Scanner scanner;
    private final Random random;

    public Cinema() {
        films = new ArrayList<>();
        scanner = new Scanner(System.in);
        random = new Random();

        availableGenres = new ArrayList<>(List.of(
            "Action", "Comedy", "Drama", "Science-Fiction",
            "Horror", "Animation", "Thriller", "Romance",
            "Documentary", "Fantasy"
        ));

        initializeFilms();
    }

    public void addMovie(Film film) {
        films.add(film);
    }

    // --- RECOMMENDATION MENU ---

    public void recommendMovies() {
        if (films.isEmpty()) {
            System.out.println("No movies in the library to make recommendations.");
            return;
        }

        System.out.println("\n--- Movie Recommendation ---");
        System.out.println("1. Recommend by genre");
        System.out.println("2. Recommend a random movie");
        System.out.println("3. Recommend by director");
        System.out.println("4. Recommend by year");
        System.out.println("5. Recommend by minimum rating");
        System.out.println("6. Add a movie");
        System.out.println("7. Preference");
        System.out.print("Choose an option (1-7): ");

        switch (scanner.nextLine()) {
            case "1":
                recommendByGenre();
                break;
            case "2":
                recommendRandomMovie();
                break;
            case "3":
                recommendByDirector();
                break;
            case "4":
                recommendByYear();
                break;
            case "5":
                recommendByRating();
                break;
            case "6":
                addMovieManually();
                break;
            case "7":
                preference();
                break;
            default:
                System.out.println("Invalid option.");
        }
    }

    private void recommendByGenre() {
        String genre = suggestGenres();

        List<Film> matches = films.stream()
            .filter(film -> film.getGenre().equalsIgnoreCase(genre))
            .collect(Collectors.toList());

        if (matches.isEmpty()) {
            System.out.println("No movie found in this genre.");
            return;
        }
        printRecommendations("\n--- Recommendations for the genre " + genre + " ---", matches);
    }

    private void recommendRandomMovie() {
        if (films.isEmpty()) {
            System.out.println("No movies in the library.");
            return;
        }

        Film recommended = films.get(random.nextInt(films.size()));
        System.out.println("\n--- Random Recommendation ---");
        System.out.println("Recommended movie: " + recommended);

        List<Film> sameGenre = films.stream()
            .filter(film -> film.getGenre().equals(recommended.getGenre())
                    && !film.getTitle().equals(recommended.getTitle()))
            .limit(2)
            .collect(Collectors.toList());

        if (!sameGenre.isEmpty()) {
            System.out.println("\nOther movies in the same genre:");
            sameGenre.forEach(System.out::println);
        }
    }

    private void recommendByDirector() {
        String director = suggestDirectors();

        List<Film> matches = films.stream()
            .filter(film -> film.getDirector().equalsIgnoreCase(director))
            .collect(Collectors.toList());

        if (matches.isEmpty()) {
            System.out.println("No movie found for this director.");
            return;
        }
        printRecommendations("\n--- Recommendations for the director " + director + " ---", matches);
    }

    private void recommendByYear() {
        int year = suggestYears();

        List<Film> matches = films.stream()
            .filter(film -> film.getYear() == year)
            .collect(Collectors.toList());

        if (matches.isEmpty()) {
            System.out.println("No movie found for this year.");
            return;
        }
        printRecommendations("\n--- Recommendations for the year " + year + " ---", matches);
    }

    // Ratings are treated as a floor: everything rated at or above the entered value.
    private void recommendByRating() {
        double minRating = readRating("Enter a minimum rating between 0 and 10: ");

        List<Film> matches = films.stream()
            .filter(film -> film.getRating() >= minRating)
            .collect(Collectors.toList());

        if (matches.isEmpty()) {
            System.out.println("No movie found at or above this rating.");
            return;
        }
        printRecommendations("\n--- Recommendations rated " + minRating + " or higher ---", matches);
    }

    // Picks up to 3 films at random from the candidate list, without repeating any.
    private void printRecommendations(String header, List<Film> candidates) {
        System.out.println(header);
        int count = Math.min(3, candidates.size());
        for (int i = 0; i < count; i++) {
            Film pick = candidates.remove(random.nextInt(candidates.size()));
            System.out.println("Recommendation " + (i + 1) + ": " + pick);
        }
    }

    // --- USER INPUT ---

    private int readInt(String prompt) {
        System.out.print(prompt);
        while (true) {
            try {
                return Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                System.out.println("Please enter a valid number.");
                System.out.print(prompt);
            }
        }
    }

    private double readRating(String prompt) {
        System.out.print(prompt);
        while (true) {
            try {
                double value = Double.parseDouble(scanner.nextLine().trim());
                if (value >= 0 && value <= 10) {
                    return value;
                }
                System.out.println("The rating must be between 0 and 10.");
            } catch (NumberFormatException e) {
                System.out.println("Please enter a valid number.");
            }
            System.out.print(prompt);
        }
    }

    private void addMovieManually() {
        System.out.println("\n--- Add a Movie ---");

        System.out.print("Enter the movie title: ");
        String title = scanner.nextLine();

        System.out.print("Enter the movie genre: ");
        String genre = scanner.nextLine();

        System.out.print("Enter the movie director: ");
        String director = scanner.nextLine();

        int year = readInt("Enter the movie release year: ");
        double rating = readRating("Enter the movie rating (between 0 and 10): ");

        addMovie(new Film(title, director, year, genre, rating));
        System.out.println("Movie added successfully!");
    }

    private void preference() {
        System.out.println("\n--- Preference ---");

        System.out.print("Enter the title of the movie you prefer: ");
        String title = scanner.nextLine();

        System.out.print("Enter the genre of the movie you prefer: ");
        String genre = scanner.nextLine();

        System.out.print("Enter the director of the movie you prefer: ");
        String director = scanner.nextLine();

        int year = readInt("Enter the release year of the movie you prefer: ");
        double rating = readRating("Enter the rating of the movie you prefer (between 0 and 10): ");

        List<Film> matches = films.stream()
            .filter(film -> film.getTitle().equalsIgnoreCase(title)
                    && film.getGenre().equalsIgnoreCase(genre)
                    && film.getDirector().equalsIgnoreCase(director)
                    && film.getYear() == year
                    && film.getRating() == rating)
            .collect(Collectors.toList());

        if (matches.isEmpty()) {
            System.out.println("No movie found matching your preference.");
            return;
        }

        System.out.println("\n--- Movies matching your preference ---");
        matches.forEach(System.out::println);
    }

    // --- SELECTION PROMPTS ---

    private String suggestGenres() {
        System.out.println("\nPlease choose a genre from the following:");
        for (int i = 0; i < availableGenres.size(); i++) {
            System.out.println((i + 1) + ". " + availableGenres.get(i));
        }

        while (true) {
            int choice = readInt("Enter the number of the desired genre: ");
            if (choice > 0 && choice <= availableGenres.size()) {
                return availableGenres.get(choice - 1);
            }
            System.out.println("Invalid choice. Please try again.");
        }
    }

    private String suggestDirectors() {
        System.out.println("\nPlease choose a director from the following:");
        List<String> directors = films.stream()
            .map(Film::getDirector)
            .distinct()
            .collect(Collectors.toList());
        for (int i = 0; i < directors.size(); i++) {
            System.out.println((i + 1) + ". " + directors.get(i));
        }

        while (true) {
            int choice = readInt("Enter the number of the desired director: ");
            if (choice > 0 && choice <= directors.size()) {
                return directors.get(choice - 1);
            }
            System.out.println("Invalid choice. Please try again.");
        }
    }

    private int suggestYears() {
        System.out.println("\nPlease choose a year from the following:");
        List<Integer> years = films.stream()
            .map(Film::getYear)
            .distinct()
            .collect(Collectors.toList());
        for (int i = 0; i < years.size(); i++) {
            System.out.println((i + 1) + ". " + years.get(i));
        }

        while (true) {
            int choice = readInt("Enter the number of the desired year: ");
            if (choice > 0 && choice <= years.size()) {
                return years.get(choice - 1);
            }
            System.out.println("Invalid choice. Please try again.");
        }
    }

    // --- BROWSING AND MAIN MENU ---

    public void displayAllMovies() {
        if (films.isEmpty()) {
            System.out.println("No movies in the library.");
            return;
        }
        System.out.println("\n--- Movie List ---");
        films.forEach(System.out::println);
    }

    public void mainMenu() {
        while (true) {
            System.out.println("\n--- Cinema Manager ---");
            System.out.println("1. Display all movies");
            System.out.println("2. Recommend movies");
            System.out.println("3. Exit");
            System.out.print("Choose an option (1-3): ");

            switch (scanner.nextLine()) {
                case "1":
                    displayAllMovies();
                    break;
                case "2":
                    recommendMovies();
                    break;
                case "3":
                    System.out.println("Thank you for using the Cinema Manager. Goodbye!");
                    return;
                default:
                    System.out.println("Invalid option. Please try again.");
            }
        }
    }

    private void initializeFilms() {
        addMovie(new Film("Inception", "Christopher Nolan", 2010, "Science-Fiction", 8.5));
        addMovie(new Film("Interstellar", "Christopher Nolan", 2014, "Science-Fiction", 8.2));
        addMovie(new Film("Matrix", "Lana Wachowski", 1999, "Science-Fiction", 8.1));
        addMovie(new Film("The Lion King", "Roger Allers", 1994, "Animation", 7.8));
        addMovie(new Film("Ratatouille", "Brad Bird", 2007, "Animation", 8.0));
        addMovie(new Film("The Godfather", "Francis Ford Coppola", 1972, "Drama", 8.4));
        addMovie(new Film("Pulp Fiction", "Quentin Tarantino", 1994, "Drama", 8.9));
        addMovie(new Film("Avengers", "Joss Whedon", 2012, "Action", 7.9));
        addMovie(new Film("John Wick", "Chad Stahelski", 2014, "Action", 8.1));
    }
}
