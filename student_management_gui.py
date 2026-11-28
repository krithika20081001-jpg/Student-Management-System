import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

DB_NAME = "students.db"


class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x650")
        self.root.minsize(850, 550)

        self.connection = sqlite3.connect(DB_NAME)
        self.create_table()

        self.selected_roll_no = None
        self.build_interface()
        self.load_students()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def create_table(self):
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                age INTEGER NOT NULL
            )
            """
        )
        self.connection.commit()

    def build_interface(self):
        heading = ttk.Label(
            self.root,
            text="STUDENT MANAGEMENT SYSTEM",
            font=("Arial", 20, "bold")
        )
        heading.pack(pady=15)

        form = ttk.LabelFrame(self.root, text="Student Details", padding=12)
        form.pack(fill="x", padx=20, pady=8)

        ttk.Label(form, text="Roll Number").grid(row=0, column=0, sticky="w", padx=5, pady=6)
        self.roll_entry = ttk.Entry(form, width=25)
        self.roll_entry.grid(row=0, column=1, padx=5, pady=6)

        ttk.Label(form, text="Student Name").grid(row=0, column=2, sticky="w", padx=5, pady=6)
        self.name_entry = ttk.Entry(form, width=25)
        self.name_entry.grid(row=0, column=3, padx=5, pady=6)

        ttk.Label(form, text="Department").grid(row=1, column=0, sticky="w", padx=5, pady=6)
        self.department_entry = ttk.Entry(form, width=25)
        self.department_entry.grid(row=1, column=1, padx=5, pady=6)

        ttk.Label(form, text="Age").grid(row=1, column=2, sticky="w", padx=5, pady=6)
        self.age_entry = ttk.Entry(form, width=25)
        self.age_entry.grid(row=1, column=3, padx=5, pady=6)

        actions = ttk.Frame(self.root)
        actions.pack(fill="x", padx=20, pady=8)

        ttk.Button(actions, text="Add Student", command=self.add_student).pack(side="left", padx=4)
        ttk.Button(actions, text="Update Selected", command=self.update_student).pack(side="left", padx=4)
        ttk.Button(actions, text="Delete Selected", command=self.delete_student).pack(side="left", padx=4)
        ttk.Button(actions, text="Clear Fields", command=self.clear_fields).pack(side="left", padx=4)

        search_frame = ttk.LabelFrame(self.root, text="Search Students", padding=10)
        search_frame.pack(fill="x", padx=20, pady=8)

        self.search_entry = ttk.Entry(search_frame, width=35)
        self.search_entry.pack(side="left", padx=5)
        ttk.Button(search_frame, text="Search", command=self.search_students).pack(side="left", padx=5)
        ttk.Button(search_frame, text="Show All", command=self.load_students).pack(side="left", padx=5)

        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("roll_no", "name", "department", "age")
        self.student_table = ttk.Treeview(
            table_frame, columns=columns, show="headings", height=14
        )

        self.student_table.heading("roll_no", text="Roll Number")
        self.student_table.heading("name", text="Student Name")
        self.student_table.heading("department", text="Department")
        self.student_table.heading("age", text="Age")

        self.student_table.column("roll_no", width=150, anchor="center")
        self.student_table.column("name", width=250)
        self.student_table.column("department", width=200)
        self.student_table.column("age", width=100, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.student_table.yview
        )
        self.student_table.configure(yscrollcommand=scrollbar.set)
        self.student_table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.student_table.bind("<<TreeviewSelect>>", self.select_student)

        self.status_label = ttk.Label(self.root, text="Ready", anchor="w")
        self.status_label.pack(fill="x", padx=20, pady=(0, 10))

    def get_form_data(self):
        roll_no = self.roll_entry.get().strip()
        name = self.name_entry.get().strip()
        department = self.department_entry.get().strip()
        age_text = self.age_entry.get().strip()

        if not all((roll_no, name, department, age_text)):
            messagebox.showwarning("Missing Details", "Please fill in all fields.")
            return None

        try:
            age = int(age_text)
            if age <= 0 or age > 120:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Age", "Enter a valid age between 1 and 120.")
            return None

        return roll_no, name, department, age

    def add_student(self):
        data = self.get_form_data()
        if data is None:
            return

        try:
            self.connection.execute(
                "INSERT INTO students (roll_no, name, department, age) VALUES (?, ?, ?, ?)",
                data
            )
            self.connection.commit()
            self.load_students()
            self.clear_fields()
            messagebox.showinfo("Success", "Student added successfully.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Roll Number", "This roll number already exists.")

    def load_students(self):
        self.display_rows(
            self.connection.execute(
                "SELECT roll_no, name, department, age FROM students ORDER BY roll_no"
            ).fetchall()
        )
        self.status_label.config(text=f"Total students: {len(self.student_table.get_children())}")

    def display_rows(self, rows):
        for item in self.student_table.get_children():
            self.student_table.delete(item)
        for row in rows:
            self.student_table.insert("", "end", values=row)

    def search_students(self):
        keyword = self.search_entry.get().strip()
        if not keyword:
            self.load_students()
            return

        rows = self.connection.execute(
            """
            SELECT roll_no, name, department, age
            FROM students
            WHERE roll_no LIKE ? OR name LIKE ? OR department LIKE ?
            ORDER BY roll_no
            """,
            (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
        ).fetchall()
        self.display_rows(rows)
        self.status_label.config(text=f"Search results: {len(rows)}")

    def select_student(self, _event=None):
        selected = self.student_table.selection()
        if not selected:
            return

        values = self.student_table.item(selected[0], "values")
        self.selected_roll_no = values[0]
        self.clear_entries_only()
        self.roll_entry.insert(0, values[0])
        self.name_entry.insert(0, values[1])
        self.department_entry.insert(0, values[2])
        self.age_entry.insert(0, values[3])

    def update_student(self):
        if self.selected_roll_no is None:
            messagebox.showwarning("Select Student", "Select a student from the table first.")
            return

        data = self.get_form_data()
        if data is None:
            return

        try:
            self.connection.execute(
                """
                UPDATE students
                SET roll_no = ?, name = ?, department = ?, age = ?
                WHERE roll_no = ?
                """,
                (*data, self.selected_roll_no)
            )
            self.connection.commit()
            self.load_students()
            self.clear_fields()
            messagebox.showinfo("Success", "Student updated successfully.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Roll Number", "That roll number is already in use.")

    def delete_student(self):
        if self.selected_roll_no is None:
            messagebox.showwarning("Select Student", "Select a student from the table first.")
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            f"Delete student with roll number {self.selected_roll_no}?"
        )
        if not confirmed:
            return

        self.connection.execute(
            "DELETE FROM students WHERE roll_no = ?", (self.selected_roll_no,)
        )
        self.connection.commit()
        self.load_students()
        self.clear_fields()
        messagebox.showinfo("Success", "Student deleted successfully.")

    def clear_entries_only(self):
        for entry in (
            self.roll_entry, self.name_entry,
            self.department_entry, self.age_entry
        ):
            entry.delete(0, tk.END)

    def clear_fields(self):
        self.clear_entries_only()
        self.selected_roll_no = None
        for item in self.student_table.selection():
            self.student_table.selection_remove(item)

    def close_app(self):
        self.connection.close()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = StudentManagementApp(window)
    window.mainloop()
