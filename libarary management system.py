import csv
from datetime import datetime, timedelta

with open('library_records.csv', 'a', newline='') as file:
    writer = csv.writer(file)

    while True:
        name = input("Enter student name: ")
        book = input("Enter book title: ")

        borrow_date = datetime.today()
        due_date = borrow_date + timedelta(days=7)

        writer.writerow([name, book, f'"{borrow_date_str}"', f'"{due_date.strftime("%Y-%m-%d")}"'])
        ("%Y-%m-%d")])
        print(f"Record saved! Borrow date: {borrow_date.strftime('%Y-%m-%d')}, Due date: {due_date.strftime('%Y-%m-%d')}")

        if input("Add another record? (yes/no): ").lower() != 'yes':
            break

print("All records saved. Thank you!")

