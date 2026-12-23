# Hospital Management System

A menu-driven hospital management system in C for keeping patient records, doctor profiles, and appointments.

## Features

- **Patient Management**: patient registration and record lookup by ID
- **Doctor Management**: doctor profiles with specialization, phone, and availability status
- **Appointment System**: schedule, list, and cancel appointments (with date/time validation)
- **System Overview**: quick counters for patients, doctors, and appointments
- **Menu-driven console interface**

Data lives in memory only: nothing is written to disk, so records are lost when the program exits.

## Technologies Used

- **Language**: C (C11)
- **Compiler**: GCC

## Project Structure

- `main.c` - Program entry point, menu handlers, initialization
- `hospital.h` - Data structures, constants, and function prototypes
- `patient.c` - Patient management module
- `doctor.c` - Doctor management module
- `appointment.c` - Appointment scheduling module
- `utils.c` - Date/time validation, input helpers, menu display

## Compilation

Compile every source file together, from inside this folder:

```sh
gcc -std=c11 -Wall -Wextra *.c -o hospital.exe
```

Run it with `hospital.exe`.
