# Salon Management System 💈

A simple **Salon Appointment Management System** built using **Python**.  
This project uses **SQLite** for database storage, **tkinter** for a date picker GUI, and follows **OOP (Object Oriented Programming)** concepts.

---

## Features

- Add new customer appointments
- View all appointments in a table format
- Update existing appointments
- Delete appointments with confirmation
- Search appointments by customer name
- Filter appointments by date
- View total revenue
- GUI date picker using tkinter calendar

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SQLite (sqlite3) | Database to store appointments |
| tkinter + tkcalendar | GUI calendar for date selection |
| tabulate | Display data in neat table format |
| OOP (Class) | SalonManager class for organized code |

---

## Concepts Used

- Object Oriented Programming (Class, Object, Methods, `__init__`)
- SQLite CRUD Operations (INSERT, SELECT, UPDATE, DELETE)
- SQL Queries (WHERE, LIKE, SUM)
- Error Handling (try/except)
- Python Data Structures (Dictionary, List, Tuple)
- String methods (join, split, strip)

---

## Project Structure

```
salon-management-system/
│
├── salon.py          # Main Python file
├── salon.db          # SQLite database (auto-created on first run)
└── README.md         # Project documentation
```

---

## How to Run

### Step 1 — Install required libraries
```bash
pip install tkcalendar tabulate
```

### Step 2 — Run the program
```bash
python salon.py
```

---

## Menu Options

```
--- Salon Management System ---
1. Show Services & Prices
2. Add Appointment
3. View All Appointments
4. Update Appointment
5. Delete Appointment
6. Search Appointment by Name
7. View Appointments by Date
8. Show Total Revenue
9. Exit
```

---

## Services Available

| ID | Service | Price |
|---|---|---|
| 1 | Haircut | Rs. 300 |
| 2 | Beard Cutting | Rs. 150 |
| 3 | Spa | Rs. 1200 |
| 4 | Massage | Rs. 800 |
| 5 | Facial | Rs. 600 |

---

## Database Table Structure

```sql
CREATE TABLE appointments (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    name     TEXT,
    date     TEXT,
    services TEXT,
    cost     REAL
)
```

---

## About

This project was built as part of my learning journey in Python development.  
It covers core Python concepts like OOP, SQLite database operations, error handling,  
and GUI programming — making it a complete beginner-level Python project.

**Developer:** Mayur Shinde  
**Course:** Diploma in Computer Engineering  
**Location:** Thane, Maharashtra
