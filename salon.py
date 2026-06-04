import sqlite3
import tkinter as tk
from tkcalendar import Calendar
from tabulate import tabulate


# ===================== Date Picker =====================
# This function opens a calendar popup window using tkinter
# User selects a date and clicks OK, then the window closes
# It returns the selected date as a string like "03-06-2025"

def pick_date():
    selected_date = None

    def set_date():
        nonlocal selected_date
        selected_date = cal.get_date()
        root.destroy()

    root = tk.Tk()
    root.title("Select Appointment Date")
    root.geometry("300x300")

    cal = Calendar(root, selectmode="day", date_pattern="dd-mm-yyyy")
    cal.pack(pady=20)

    tk.Button(root, text="OK", command=set_date).pack(pady=10)  

    root.mainloop()
    return selected_date


# ===================== SalonManager Class =====================
# I used OOP here by creating a SalonManager class
# This class handles all database operations like add, view, update, delete
# Using a class makes the code organized and reusable

class SalonManager:

    # __init__ runs automatically when we create an object of this class
    # It sets up the database connection and creates the table
    def __init__(self):
        self.conn = sqlite3.connect("salon.db")
        self.cursor = self.conn.cursor()
        self.create_table()

        # Service menu stored as a dictionary
        # Key = service ID, Value = (service name, price)
        self.services = {
            1: ("Haircut", 300),
            2: ("Beard Cutting", 150),
            3: ("Spa", 1200),
            4: ("Massage", 800),
            5: ("Facial", 600)
        }

    # This method creates the appointments table if it doesn't already exist
    def create_table(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS appointments (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT,
                                date TEXT,
                                services TEXT,
                                cost REAL)""")
        self.conn.commit()

    # This method prints the services menu on the screen
    def show_services(self):
        print("\n--- Salon Services Menu ---")
        for sid, (sname, price) in self.services.items():
            print(f"{sid}. {sname} - Rs.{price}")
        print("---------------------------")

    # This method adds a new appointment to the database
    # It also calculates the total cost based on selected services
    def add_appointment(self, name, date, selected_ids):
        chosen_services = []
        total_cost = 0

        for sid in selected_ids:
            if sid in self.services:
                chosen_services.append(self.services[sid][0])
                total_cost += self.services[sid][1]
            else:
                print(f"  Service ID {sid} not found, skipping.")

        if chosen_services:
            service_str = ", ".join(chosen_services)
            self.cursor.execute(
                "INSERT INTO appointments (name, date, services, cost) VALUES (?, ?, ?, ?)",
                (name, date, service_str, total_cost)
            )
            self.conn.commit()

            print("\n Appointment Booked Successfully!\n")
            print("------ Appointment Details ------")
            print(f"Customer Name     : {name}")
            print(f"Appointment Date  : {date}")
            print(f"Selected Services : {service_str}")
            print(f"Total Price       : Rs.{total_cost}")
            print("---------------------------------")
            print("Thank you for booking with us!\n")
        else:
            print(" No valid services selected!")

    # This method fetches and displays all appointments from the database
    # I used tabulate library to show data in a neat grid format
    def view_appointments(self):
        self.cursor.execute("SELECT * FROM appointments")
        rows = self.cursor.fetchall()
        if rows:
            headers = ["ID", "Name", "Date", "Services", "Cost (Rs.)"]
            print("\n--- All Appointments ---")
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        else:
            print("  No appointments found.")

    # This method updates an existing appointment by ID
    def update_appointment(self, aid, new_date, new_service_ids):
        chosen_services = []
        total_cost = 0

        for sid in new_service_ids:
            if sid in self.services:
                chosen_services.append(self.services[sid][0])
                total_cost += self.services[sid][1]

        if chosen_services:
            service_str = ", ".join(chosen_services)
            self.cursor.execute(
                "UPDATE appointments SET date=?, services=?, cost=? WHERE id=?",
                (new_date, service_str, total_cost, aid)
            )
            self.conn.commit()
            print(f"\n Appointment {aid} updated successfully!")
        else:
            print(" No valid services selected for update!")

    # This method deletes an appointment by ID
    def delete_appointment(self, aid):
        self.cursor.execute("DELETE FROM appointments WHERE id=?", (aid,))
        self.conn.commit()
        print(f"\n Appointment {aid} deleted successfully!")

    # This method searches appointments by customer name
    # I used SQL LIKE query so it works even with partial name
    # For example: searching "Ra" will find "Rahul", "Ram", etc.
    def search_by_name(self, name):
        self.cursor.execute(
            "SELECT * FROM appointments WHERE name LIKE ?",
            ('%' + name + '%',)
        )
        rows = self.cursor.fetchall()
        if rows:
            headers = ["ID", "Name", "Date", "Services", "Cost (Rs.)"]
            print(f"\n--- Search Results for '{name}' ---")
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        else:
            print(f"  No appointments found for '{name}'.")

    # This method filters and shows appointments for a specific date
    # I used SQL WHERE clause with exact date match
    def appointments_by_date(self, date):
        self.cursor.execute(
            "SELECT * FROM appointments WHERE date=?",
            (date,)
        )
        rows = self.cursor.fetchall()
        if rows:
            headers = ["ID", "Name", "Date", "Services", "Cost (Rs.)"]
            print(f"\n--- Appointments on {date} ---")
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        else:
            print(f"  No appointments found on {date}.")

    # This method calculates and shows the total revenue
    # I used SQL SUM() aggregate function for this
    def total_revenue(self):
        self.cursor.execute("SELECT SUM(cost) FROM appointments")
        total = self.cursor.fetchone()[0]
        print(f"\n Total Revenue: Rs.{total if total else 0}")

    # This method closes the database connection properly
    def close(self):
        self.conn.close()


# ===================== Main Program =====================
# Creating an object of SalonManager class
# All operations will be done through this object

salon = SalonManager()

while True:
    print("\n--- Salon Management System ---")
    print("1. Show Services & Prices")
    print("2. Add Appointment")
    print("3. View All Appointments")
    print("4. Update Appointment")
    print("5. Delete Appointment")
    print("6. Search Appointment by Name")
    print("7. View Appointments by Date")
    print("8. Show Total Revenue")
    print("9. Exit")

    # try/except used here for error handling
    # If user types letters instead of a number, it won't crash
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print(" Invalid input! Please enter a number.")
        continue

    if choice == 1:
        salon.show_services()

    elif choice == 2:
        salon.show_services()
        name = input("Enter Customer Name: ").strip()
        if not name:
            print(" Name cannot be empty!")
            continue
        print(" Please select a date from the calendar window...")
        date = pick_date()
        if not date:
            print(" No date selected!")
            continue
        print(f" You selected: {date}")
        try:
            selected = input("Enter Service IDs (comma separated, e.g. 1,2): ")
            selected_ids = [int(x.strip()) for x in selected.split(",")]
            salon.add_appointment(name, date, selected_ids)
        except ValueError:
            print(" Invalid service IDs! Please enter numbers only.")

    elif choice == 3:
        salon.view_appointments()

    elif choice == 4:
        salon.view_appointments()
        try:
            aid = int(input("Enter Appointment ID to update: "))
            print(" Please select a new date from the calendar window...")
            new_date = pick_date()
            if not new_date:
                print(" No date selected!")
                continue
            print(f" You selected: {new_date}")
            salon.show_services()
            selected = input("Enter New Service IDs (comma separated): ")
            selected_ids = [int(x.strip()) for x in selected.split(",")]
            salon.update_appointment(aid, new_date, selected_ids)
        except ValueError:
            print(" Invalid input! Please enter numbers only.")

    elif choice == 5:
        salon.view_appointments()
        try:
            aid = int(input("Enter Appointment ID to delete: "))
            confirm = input(f"Are you sure you want to delete appointment {aid}? (yes/no): ")
            if confirm.lower() == "yes":
                salon.delete_appointment(aid)
            else:
                print(" Deletion cancelled.")
        except ValueError:
            print(" Invalid ID! Please enter a number.")

    elif choice == 6:
        name = input("Enter customer name to search: ").strip()
        if name:
            salon.search_by_name(name)
        else:
            print(" Please enter a name to search.")

    elif choice == 7:
        print(" Please select a date from the calendar window...")
        date = pick_date()
        if date:
            salon.appointments_by_date(date)
        else:
            print(" No date selected!")

    elif choice == 8:
        salon.total_revenue()

    elif choice == 9:
        salon.close()
        print("\n Thank you! Goodbye.")
        break

    else:
        print(" Invalid choice! Please enter a number between 1 and 9.")
