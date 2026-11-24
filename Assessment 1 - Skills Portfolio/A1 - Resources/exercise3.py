import os
import tkinter as tk
from tkinter import messagebox


BACKGROUND = "#F9F4D3"
CARD = "#FFFFFF"
HEADER = "#596B83"
TEXT = "#797979"
BUTTON = "#C0B8A7"


def find_student_file():
    folder = os.path.dirname(os.path.abspath(__file__))
    paths = [
        os.path.join(folder, "studentMarks.txt"),
        os.path.join(folder, "..", "A1 - Resources", "studentMarks.txt"),
    ]

    for path in paths:
        if os.path.isfile(path):
            return os.path.abspath(path)

    raise FileNotFoundError("Could not find studentMarks.txt")


class StudentManager:
    def __init__(self, root):
        self.root = root
        self.file_name = find_student_file()
        self.students = self.load_students()

        root.title("Student Manager")
        root.geometry("700x600")
        root.resizable(False, False)
        root.configure(bg=BACKGROUND)

        self.home = tk.Frame(root, bg=BACKGROUND)
        self.results = tk.Frame(root, bg=BACKGROUND)
        self.home.place(x=0, y=0, relwidth=1, relheight=1)
        self.results.place(x=0, y=0, relwidth=1, relheight=1)

        self.make_home_screen()
        self.make_results_screen()
        self.show_home()

    def make_header(self, parent, text):
        header = tk.Frame(parent, bg=HEADER, height=105)
        header.pack(fill="x")
        header.pack_propagate(False)
        label = tk.Label(
            header,
            text=text,
            bg=HEADER,
            fg="white",
            font=("Avenir Next", 30, "bold"),
        )
        label.pack(expand=True)
        return label

    def make_home_screen(self):
        self.make_header(self.home, "STUDENTS RESULTS MANAGER")

        card = tk.Frame(self.home, bg=CARD)
        card.pack(pady=20, padx=30, fill="both", expand=True)

        buttons = (
            ("View All Records", self.view_all),
            ("Find Student", self.find_student_window),
            ("Highest Total", self.view_highest),
            ("Lowest Total", self.view_lowest),
            ("Sort Records", self.sort_window),
            ("Add Student", self.add_student_window),
            ("Delete Student", self.delete_student_window),
            ("Update Student", self.update_student_window),
        )

        menu = tk.Frame(card, bg=CARD)
        menu.place(relx=0.5, rely=0.5, anchor="center")

        for i, (text, command) in enumerate(buttons):
            tk.Button(
                menu,
                text=text,
                command=command,
                bg=BUTTON,
                fg="#333333",
                relief="flat",
                font=("Arial", 12, "bold"),
                width=20,
                height=2,
                cursor="hand2",
            ).grid(row=i // 2, column=i % 2, padx=8, pady=8)

    def make_results_screen(self):
        self.results_title = self.make_header(
            self.results, "STUDENT RESULTS"
        )

        card = tk.Frame(self.results, bg=CARD)
        card.pack(pady=20, padx=30, fill="both", expand=True)

        self.output = tk.Text(
            card,
            wrap="word",
            font=("Arial", 11),
            bg=CARD,
            fg=TEXT,
            padx=12,
            pady=12,
            relief="flat",
        )
        self.output.pack(side="top", fill="both", expand=True)

        bottom = tk.Frame(card, bg=CARD)
        bottom.pack(side="bottom", fill="x")

        tk.Button(
            bottom,
            text="Back",
            command=self.show_home,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            font=("Arial", 12, "bold"),
            width=15,
            height=2,
        ).pack(side="left", padx=20, pady=20)

        tk.Button(
            bottom,
            text="Quit",
            command=self.root.destroy,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            font=("Arial", 12, "bold"),
            width=12,
            height=1,
        ).pack(side="right", padx=20, pady=20)

    def show_home(self):
        self.home.tkraise()

    def load_students(self):
        with open(self.file_name, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if not lines:
            raise ValueError("studentMarks.txt is empty.")

        try:
            count = int(lines[0])
        except ValueError:
            raise ValueError("The first line must contain the student count.")

        if len(lines) - 1 != count:
            raise ValueError(
                "Expected {} students, found {}.".format(count, len(lines) - 1)
            )

        students = []
        for number, line in enumerate(lines[1:], start=2):
            fields = [field.strip() for field in line.split(",")]
            if len(fields) != 6:
                raise ValueError(
                    "Line {} is not a valid student record.".format(number)
                )

            code, name, cw1, cw2, cw3, exam = fields
            students.append(
                self.check_student(code, name, cw1, cw2, cw3, exam)
            )
        return students

    def check_student(self, code, name, cw1, cw2, cw3, exam):
        try:
            code_number = int(code)
        except ValueError:
            raise ValueError("Student number must be a whole number.")

        if not 1000 <= code_number <= 9999:
            raise ValueError("Student number must be from 1000 to 9999.")
        if not name.strip():
            raise ValueError("Student name cannot be empty.")

        marks = []
        for value, maximum, label in (
            (cw1, 20, "Coursework 1"),
            (cw2, 20, "Coursework 2"),
            (cw3, 20, "Coursework 3"),
            (exam, 100, "Exam mark"),
        ):
            try:
                mark = int(value)
            except ValueError:
                raise ValueError("{} must be a whole number.".format(label))
            if mark < 0 or mark > maximum:
                raise ValueError(
                    "{} must be between 0 and {}.".format(label, maximum)
                )
            marks.append(mark)

        return {
            "code": str(code_number),
            "name": name.strip(),
            "cw1": marks[0],
            "cw2": marks[1],
            "cw3": marks[2],
            "exam": marks[3],
        }

    def save_students(self):
        with open(self.file_name, "w", encoding="utf-8", newline="") as file:
            file.write(str(len(self.students)) + "\n")
            for student in self.students:
                file.write(
                    "{},{},{},{},{},{}\n".format(
                        student["code"],
                        student["name"],
                        student["cw1"],
                        student["cw2"],
                        student["cw3"],
                        student["exam"],
                    )
                )

    def percentage(self, student):
        coursework = student["cw1"] + student["cw2"] + student["cw3"]
        return (coursework + student["exam"]) / 160 * 100

    def grade(self, student):
        percent = self.percentage(student)
        if percent >= 70:
            return "A"
        if percent >= 60:
            return "B"
        if percent >= 50:
            return "C"
        if percent >= 40:
            return "D"
        return "F"

    def format_student(self, student):
        coursework = student["cw1"] + student["cw2"] + student["cw3"]
        return (
            "Student Name: {}\n"
            "Student Number: {}\n"
            "Total coursework mark: {}/60\n"
            "Exam Mark: {}/100\n"
            "Overall percentage: {:.2f}%\n"
            "Student grade: {}\n"
        ).format(
            student["name"],
            student["code"],
            coursework,
            student["exam"],
            self.percentage(student),
            self.grade(student),
        )

    def show_records(self, title, students, include_summary=False):
        self.results_title.config(text=title.upper())
        self.output.delete("1.0", "end")

        if not students:
            self.output.insert("end", "No student records found.")
        else:
            text = "\n\n".join(self.format_student(student) for student in students)
            self.output.insert("end", text)

            if include_summary:
                average = sum(
                    self.percentage(student) for student in students
                ) / len(students)
                self.output.insert(
                    "end",
                    "\n\nCLASS SUMMARY\n"
                    "Total number of students: {}\n"
                    "Average percentage mark: {:.2f}%".format(
                        len(students), average
                    ),
                )

        self.output.see("1.0")
        self.results.tkraise()

    def view_all(self):
        self.show_records("All Student Records", self.students, True)

    def find_student(self, search_text):
        search_text = search_text.strip().casefold()
        for student in self.students:
            if search_text in (
                student["name"].casefold(),
                student["code"].casefold(),
            ):
                return student
        return None

    def find_student_window(self):
        window = tk.Toplevel(self.root)
        window.title("Find Student")
        window.configure(bg=CARD)

        tk.Label(
            window, text="Name or student number:", bg=CARD
        ).pack(pady=(12, 4))
        search = tk.Entry(window, width=30)
        search.pack(padx=20)
        search.focus_set()

        def search_now():
            student = self.find_student(search.get())
            if student is None:
                messagebox.showerror(
                    "Not Found", "No matching student was found.", parent=window
                )
            else:
                window.destroy()
                self.show_records("Student Record", [student])

        tk.Button(
            window,
            text="Search",
            command=search_now,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            width=16,
        ).pack(pady=12)
        search.bind("<Return>", lambda event: search_now())

    def view_highest(self):
        if self.students:
            student = max(self.students, key=self.percentage)
            self.show_records("Highest Total Score", [student])

    def view_lowest(self):
        if self.students:
            student = min(self.students, key=self.percentage)
            self.show_records("Lowest Total Score", [student])

    def sort_window(self):
        window = tk.Toplevel(self.root)
        window.title("Sort Records")
        window.configure(bg=CARD)

        direction = tk.StringVar(value="Ascending")
        tk.Radiobutton(
            window, text="Ascending", variable=direction, value="Ascending",
            bg=CARD
        ).pack(anchor="w", padx=25, pady=(12, 4))
        tk.Radiobutton(
            window, text="Descending", variable=direction, value="Descending",
            bg=CARD
        ).pack(anchor="w", padx=25)

        def apply_sort():
            reverse = direction.get() == "Descending"
            sorted_students = sorted(
                self.students,
                key=lambda student: student["name"].casefold(),
                reverse=reverse,
            )
            window.destroy()
            self.show_records(direction.get() + " Student Records", sorted_students)

        tk.Button(
            window,
            text="Sort",
            command=apply_sort,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            width=12,
        ).pack(pady=12)

    def student_window(self, title, student=None):
        window = tk.Toplevel(self.root)
        window.title(title)
        window.configure(bg=CARD)
        window.resizable(False, False)

        labels = (
            ("Student number", "code"),
            ("Student name", "name"),
            ("Coursework 1", "cw1"),
            ("Coursework 2", "cw2"),
            ("Coursework 3", "cw3"),
            ("Exam mark", "exam"),
        )
        entries = {}

        for row, (label, key) in enumerate(labels):
            tk.Label(window, text=label + ":", bg=CARD).grid(
                row=row, column=0, sticky="e", padx=10, pady=5
            )
            entry = tk.Entry(window, width=28)
            entry.grid(row=row, column=1, padx=10, pady=5)
            if student:
                entry.insert(0, str(student[key]))
            entries[key] = entry

        entries["code"].focus_set()
        return window, entries

    def add_student_window(self):
        window, entries = self.student_window("Add Student")

        def save_student():
            values = {key: entry.get() for key, entry in entries.items()}
            try:
                student = self.check_student(
                    values["code"],
                    values["name"],
                    values["cw1"],
                    values["cw2"],
                    values["cw3"],
                    values["exam"],
                )
                if any(item["code"] == student["code"] for item in self.students):
                    raise ValueError("That student number already exists.")

                self.students.append(student)
                self.save_students()
            except ValueError as error:
                messagebox.showerror(
                    "Invalid Student", str(error), parent=window
                )
                return

            window.destroy()
            messagebox.showinfo(
                "Student Added", "The student was saved.", parent=self.root
            )
            self.view_all()

        tk.Button(
            window,
            text="Add Student",
            command=save_student,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            width=16,
        ).grid(row=6, column=0, columnspan=2, pady=12)

    def delete_student_window(self):
        window = tk.Toplevel(self.root)
        window.title("Delete Student")
        window.configure(bg=CARD)

        tk.Label(
            window, text="Name or student number:", bg=CARD
        ).pack(pady=(12, 4))
        search = tk.Entry(window, width=30)
        search.pack(padx=20)

        def remove_student():
            student = self.find_student(search.get())
            if student is None:
                messagebox.showerror(
                    "Not Found",
                    "No matching student was found.",
                    parent=window,
                )
                return

            if messagebox.askyesno(
                "Delete Student",
                "Delete {}?".format(student["name"]),
                parent=window,
            ):
                self.students.remove(student)
                self.save_students()
                window.destroy()
                messagebox.showinfo(
                    "Student Deleted",
                    "The student was deleted.",
                    parent=self.root,
                )
                self.view_all()

        tk.Button(
            window,
            text="Delete",
            command=remove_student,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            width=16,
        ).pack(pady=12)
        search.bind("<Return>", lambda event: remove_student())

    def update_student_window(self):
        window = tk.Toplevel(self.root)
        window.title("Update Student")
        window.configure(bg=CARD)

        tk.Label(
            window, text="Name or student number:", bg=CARD
        ).pack(pady=(12, 4))
        search = tk.Entry(window, width=30)
        search.pack(padx=20)

        def open_edit_window():
            student = self.find_student(search.get())
            if student is None:
                messagebox.showerror(
                    "Not Found",
                    "No matching student was found.",
                    parent=window,
                )
                return

            window.destroy()
            edit_window, entries = self.student_window(
                "Update Student", student
            )

            def save_update():
                values = {key: entry.get() for key, entry in entries.items()}
                try:
                    updated = self.check_student(
                        values["code"],
                        values["name"],
                        values["cw1"],
                        values["cw2"],
                        values["cw3"],
                        values["exam"],
                    )
                    if any(
                        item is not student
                        and item["code"] == updated["code"]
                        for item in self.students
                    ):
                        raise ValueError(
                            "That student number belongs to another student."
                        )

                    self.students[self.students.index(student)] = updated
                    self.save_students()
                except ValueError as error:
                    messagebox.showerror(
                        "Invalid Student", str(error), parent=edit_window
                    )
                    return

                edit_window.destroy()
                messagebox.showinfo(
                    "Student Updated",
                    "The student was updated.",
                    parent=self.root,
                )
                self.view_all()

            tk.Button(
                edit_window,
                text="Save Changes",
                command=save_update,
                bg=BUTTON,
                fg="#333333",
                relief="flat",
                width=16,
            ).grid(row=6, column=0, columnspan=2, pady=12)

        tk.Button(
            window,
            text="Edit Student",
            command=open_edit_window,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            width=16,
        ).pack(pady=12)
        search.bind("<Return>", lambda event: open_edit_window())


def main():
    try:
        root = tk.Tk()
        root.withdraw()
        StudentManager(root)
        root.deiconify()
        root.mainloop()
    except (FileNotFoundError, OSError, ValueError) as error:
        error_root = tk.Tk()
        error_root.withdraw()
        messagebox.showerror(
            "Could Not Load Students", str(error), parent=error_root
        )
        error_root.destroy()


if __name__ == "__main__":
    main()
