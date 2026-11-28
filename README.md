# Student Management System

A desktop-based Student Management System built with **Python, Tkinter, and SQLite**. It provides a graphical interface to manage student records, with data stored locally in a database.

## Features

- Add new student records
- View all saved students in a table
- Search by roll number, student name, or department
- Update a selected student record
- Delete a selected student record with confirmation
- Input validation for required fields and age
- Persistent storage using SQLite (records remain after closing the app)

## Technologies Used

- Python 3
- Tkinter – graphical user interface
- SQLite – local database
- Git and GitHub – version control

## Project Structure

```text
Student-Management-System/
├── student_management_gui.py
├── students.db                 # Created automatically when the app runs
├── README.md
└── screenshots/                # Add application screenshots here
```

## Requirements

- Python 3.x
- Tkinter (included with most standard Python installations)
- SQLite (included with Python through the sqlite3 module)

No third-party Python packages are required.

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

   ```bash
   python student_management_gui.py
   ```

4. The application window will open. Add a student using the form; the `students.db` database is created automatically in the project folder.

## How to Use

1. Enter the roll number, student name, department, and age.
2. Select **Add Student** to save a new record.
3. Select a row in the table to load its details into the form.
4. Edit the details and choose **Update Selected** to save changes.
5. Choose **Delete Selected** to remove the selected record after confirmation.
6. Use the search box to find records, or **Show All** to display every student.

## Database

The app creates a SQLite database named `students.db` and a `students` table automatically on first launch. The database file is generated locally and does not need to be committed to GitHub.

## Future Enhancements

- Admin login and role-based access
- Student marks and GPA calculator
- Export student records to CSV or PDF
- Dashboard with student statistics
- Automated tests
