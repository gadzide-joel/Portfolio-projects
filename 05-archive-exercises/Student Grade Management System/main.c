/*
 * ========================================
 * STUDENT GRADE MANAGEMENT SYSTEM
 * ========================================
 *
 * Author: GADZIDE Komi Joël
 * Date: November 2024
 * Language: C
 *
 * Description:
 * A console system for managing student records and course grades,
 * computing a credit-weighted GPA and reporting per-student transcripts.
 *
 * Features:
 * - Add students and grade entries
 * - GPA calculation from percentage grades and credits
 * - List view and per-student detail view
 *
 * Concepts demonstrated:
 * - Structure arrays
 * - Statistical calculations
 * - Menu-driven interface
 * - Input validation
 * ========================================
 */

#include <stdio.h>
#include <string.h>

#define MAX_STUDENTS 1000
#define MAX_COURSES 10
#define MAX_NAME 50

typedef struct {
    char course_code[10];
    char course_name[50];
    float grade;
    int credits;
} CourseGrade;

typedef struct {
    int student_id;
    char name[MAX_NAME];
    char program[50];
    CourseGrade courses[MAX_COURSES];
    int course_count;
    float gpa;
} Student;

typedef struct {
    Student students[MAX_STUDENTS];
    int student_count;
    int next_student_id;
} GradeSystem;

/* Drops whatever is left on the current input line. */
static void flush_line(void) {
    int c;
    while ((c = getchar()) != '\n' && c != EOF) {
    }
}

/* Prints the prompt and reads one integer.
   Returns 0 and discards the offending line when the input is not a number. */
static int read_int(const char *prompt, int *out) {
    printf("%s", prompt);
    if (scanf("%d", out) != 1) {
        flush_line();
        return 0;
    }
    return 1;
}

static int read_float(const char *prompt, float *out) {
    printf("%s", prompt);
    if (scanf("%f", out) != 1) {
        flush_line();
        return 0;
    }
    return 1;
}

static int find_student_index(const GradeSystem *sys, int student_id) {
    for (int i = 0; i < sys->student_count; i++) {
        if (sys->students[i].student_id == student_id) {
            return i;
        }
    }
    return -1;
}

void init_system(GradeSystem *sys) {
    sys->student_count = 0;
    sys->next_student_id = 1001;
}

void add_student(GradeSystem *sys) {
    if (sys->student_count >= MAX_STUDENTS) {
        printf("Error: Maximum students reached!\n");
        return;
    }

    Student *student = &sys->students[sys->student_count];

    printf("Enter student name: ");
    flush_line();
    if (fgets(student->name, sizeof(student->name), stdin) == NULL) {
        return;
    }
    student->name[strcspn(student->name, "\n")] = 0;
    if (student->name[0] == '\0') {
        printf("Error: name is required.\n");
        return;
    }

    printf("Enter program: ");
    if (fgets(student->program, sizeof(student->program), stdin) == NULL) {
        return;
    }
    student->program[strcspn(student->program, "\n")] = 0;

    // ID, counters and GPA are only committed once every field is valid,
    // so a rejected entry never burns an ID nor increments the count
    student->student_id = sys->next_student_id++;
    student->course_count = 0;
    student->gpa = 0.0f;

    sys->student_count++;
    printf("Student added successfully! ID: %d\n", student->student_id);
}

void add_grade(GradeSystem *sys) {
    int student_id;
    if (!read_int("Enter student ID: ", &student_id)) {
        printf("Error: invalid student ID!\n");
        return;
    }

    int student_index = find_student_index(sys, student_id);
    if (student_index == -1) {
        printf("Error: Student not found!\n");
        return;
    }

    Student *student = &sys->students[student_index];

    if (student->course_count >= MAX_COURSES) {
        printf("Error: Maximum courses reached for this student!\n");
        return;
    }

    CourseGrade *course = &student->courses[student->course_count];

    printf("Enter course code: ");
    flush_line();
    if (fgets(course->course_code, sizeof(course->course_code), stdin) == NULL) {
        return;
    }
    course->course_code[strcspn(course->course_code, "\n")] = 0;

    printf("Enter course name: ");
    if (fgets(course->course_name, sizeof(course->course_name), stdin) == NULL) {
        return;
    }
    course->course_name[strcspn(course->course_name, "\n")] = 0;

    if (!read_int("Enter credits: ", &course->credits) ||
        course->credits < 1 || course->credits > 10) {
        printf("Error: credits must be between 1 and 10.\n");
        return;
    }

    if (!read_float("Enter grade (0-100): ", &course->grade) ||
        course->grade < 0.0f || course->grade > 100.0f) {
        printf("Error: grade must be between 0 and 100.\n");
        return;
    }

    student->course_count++;
    printf("Grade added successfully!\n");
}

void calculate_gpa(GradeSystem *sys) {
    for (int i = 0; i < sys->student_count; i++) {
        Student *student = &sys->students[i];

        if (student->course_count == 0) {
            student->gpa = 0.0f;
            continue;
        }

        float total_points = 0.0f;
        int total_credits = 0;

        for (int j = 0; j < student->course_count; j++) {
            CourseGrade *course = &student->courses[j];

            // Convert percentage to GPA (simplified)
            float grade_point;
            if (course->grade >= 90) grade_point = 4.0f;
            else if (course->grade >= 80) grade_point = 3.0f;
            else if (course->grade >= 70) grade_point = 2.0f;
            else if (course->grade >= 60) grade_point = 1.0f;
            else grade_point = 0.0f;

            total_points += grade_point * course->credits;
            total_credits += course->credits;
        }

        student->gpa = total_credits > 0 ? total_points / total_credits : 0.0f;
    }

    printf("GPA calculated for all students!\n");
}

void display_students(GradeSystem *sys) {
    printf("\n=== ALL STUDENTS ===\n");

    if (sys->student_count == 0) {
        printf("No students registered.\n");
        return;
    }

    printf("%-10s %-20s %-15s %-6s %s\n",
           "ID", "Name", "Program", "GPA", "Courses");
    printf("------------------------------------------------------------\n");

    for (int i = 0; i < sys->student_count; i++) {
        Student *student = &sys->students[i];
        printf("%-10d %-20s %-15s %-6.2f %d\n",
               student->student_id, student->name, student->program,
               student->gpa, student->course_count);
    }
}

void display_student_details(GradeSystem *sys) {
    int student_id;
    if (!read_int("Enter student ID: ", &student_id)) {
        printf("Error: invalid student ID!\n");
        return;
    }

    int student_index = find_student_index(sys, student_id);
    if (student_index == -1) {
        printf("Error: Student not found!\n");
        return;
    }

    Student *student = &sys->students[student_index];

    printf("\n=== STUDENT DETAILS ===\n");
    printf("ID: %d\n", student->student_id);
    printf("Name: %s\n", student->name);
    printf("Program: %s\n", student->program);
    printf("GPA: %.2f\n", student->gpa);
    printf("Courses: %d\n", student->course_count);

    if (student->course_count > 0) {
        printf("\n%-12s %-20s %-8s %s\n",
               "Code", "Course Name", "Credits", "Grade");
        printf("------------------------------------------------\n");

        for (int j = 0; j < student->course_count; j++) {
            CourseGrade *course = &student->courses[j];
            printf("%-12s %-20s %-8d %.1f\n",
                   course->course_code, course->course_name,
                   course->credits, course->grade);
        }
    }
}

int main(void) {
    // Roughly 800 KB of records: keep it out of the default 1 MB stack
    static GradeSystem sys;
    int choice;

    init_system(&sys);

    printf("=== STUDENT GRADE MANAGEMENT SYSTEM ===\n");
    printf("Author: GADZIDE Komi Joël\n");

    do {
        printf("\n=== MAIN MENU ===\n");
        printf("1. Add Student\n");
        printf("2. Add Grade\n");
        printf("3. Calculate GPA\n");
        printf("4. Display All Students\n");
        printf("5. Display Student Details\n");
        printf("0. Exit\n");

        if (!read_int("Choose an option: ", &choice)) {
            choice = -1; // falls through to the default case
        }
        if (feof(stdin)) {
            break;
        }

        switch(choice) {
            case 1: add_student(&sys); break;
            case 2: add_grade(&sys); break;
            case 3: calculate_gpa(&sys); break;
            case 4: display_students(&sys); break;
            case 5: display_student_details(&sys); break;
            case 0: printf("Goodbye!\n"); break;
            default: printf("Invalid choice!\n");
        }
    } while (choice != 0);

    return 0;
}
