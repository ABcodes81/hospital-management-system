# Hospital Management System

A console-based hospital management system written in Python using object-oriented programming. Built as university coursework (Computer Programming, Jan 2026).

**Author:** Abhishek Bhaleth

## Features
- Admin login with a retry loop for wrong details
- Register, view, update and delete doctors
- View patients and discharge them (moved to a discharged list)
- Assign a doctor to a patient
- Update the admin username, password and address
- Input validation with `try/except` so bad input does not crash the program

## How it is built
| File | Purpose |
| --- | --- |
| `Main.py` | Menu loop and example data |
| `Admin.py` | Admin class: login and all management operations |
| `Doctor.py` | Doctor class with private attributes and getters/setters |
| `Patient.py` | Patient class with private attributes and doctor linking |

Flowcharts for the program are in [`docs/`](docs/), and the test table is in [`TESTING.md`](TESTING.md).

## How to run
Requires Python 3.

```
python Main.py
```

Demo login: username `admin`, password `admin123`.

## Notes
- All doctors and patients are made-up example data.
- Data is stored in memory only, so it resets every time the program closes.
