import csv
import os

FILE_NAME = "expenses.csv"

def add_expense(desc, amount):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([desc, amount])

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("Koi expense record nahi mila.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        print("\n--- Saved Expenses ---")
        for row in reader:
            if len(row) >= 2:
                print(f"{row[0]} : {row[1]}")

def total_spent():
    if not os.path.exists(FILE_NAME):
        print("\nTotal Spent: 0")
        return

    total = 0.0
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) >= 2:
                try:
                    total += float(row[1])
                except ValueError:
                    pass
    print(f"\nTotal Spent: {total}")

def main():
    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = input("Apni choice enter karein (1-4): ").strip()

        if choice == "1":
            desc = input("Description likhein: ").strip()
            try:
                amount = float(input("Amount likhein: ").strip())
                add_expense(desc, amount)
                print("Expense save ho gaya!")
            except ValueError:
                print("Amount ke liye valid number dalein.")
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_spent()
        elif choice == "4":
            print("Program band ho raha hai.")
            break
        else:
            print("Galat choice! Kripya 1 se 4 ke beech chunein.")

if __name__ == "__main__":
    main()