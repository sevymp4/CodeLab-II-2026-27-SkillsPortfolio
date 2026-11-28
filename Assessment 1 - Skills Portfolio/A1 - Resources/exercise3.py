import os
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


BACKGROUND = "#F9F4D3"
CARD = "#FFFFFF"
HEADER = "#596B83"
INK = "#797979"
BUTTON = "#C0B8A7"


def find_data_file():
    script_folder = os.path.dirname(os.path.abspath(__file__))
    possible_paths = [
        os.path.join(script_folder, "studentMarks.txt"),
        os.path.join(script_folder, "..", "A1 - Resources", "studentMarks.txt"),
    ]
    for path in possible_paths:
        if os.path.isfile(path):
            return os.path.abspath(path)
    raise FileNotFoundError("Could not find studentMarks.txt")


class StudentManager:
    def __init__(self, root):
        self.root = root
        self.data_file = find_data_file()
        self.students = self.load_students()

        root.title("Student Manager")
        root.geometry("700x600")
        root.resizable(False, False)
        root.configure(bg=BACKGROUND)
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)

        self.home_frame = tk.Frame(root, bg=BACKGROUND)
        self.results_frame = tk.Frame(root, bg=BACKGROUND)
        self.home_frame.grid(row=0, column=0, sticky="nsew")
        self.results_frame.grid(row=0, column=0, sticky="nsew")

        self.build_home()
        self.build_results()
        self.show_home()

    def build_home(self):
        header = tk.Frame(self.home_frame, bg=HEADER, height=105)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header,
            text="STUDENTS RESULTS MANAGER",
            bg=HEADER,
            fg="white",
            font=("Avenir Next", 30, "bold"),
        ).pack(expand=True)

        body = tk.Frame(self.home_frame, bg=BACKGROUND)
        body.pack(fill="both", expand=True)

        card_canvas = tk.Canvas(
            body, width=660, height=470, bg=BACKGROUND, highlightthickness=0
        )
        card_canvas.pack(expand=True)
        card_canvas.create_rectangle(10, 10, 650, 460, fill="#D8D2BE", outline="#D8D2BE")
        card_canvas.create_rectangle(0, 0, 640, 450, fill=CARD, outline=CARD)

        card = tk.Frame(card_canvas, bg=CARD)
        card_canvas.create_window(320, 225, width=610, height=420, window=card)
        menu = tk.Frame(card, bg=CARD)
        menu.pack(expand=True)

        actions = (
            ("View All Records", self.view_all),
            ("Find Student", self.view_individual),
            ("Highest Total", self.view_highest),
            ("Lowest Total", self.view_lowest),
            ("Sort Records", self.sort_records),
            ("Add Student", self.add_student),
            ("Delete Student", self.delete_student),
            ("Update Student", self.update_student),
        )
        for index, (text, command) in enumerate(actions):
            tk.Button(
                menu,
                text=text,
                command=command,
                bg=BUTTON,
                fg="#333333",
                activebackground="#AFA797",
                activeforeground="#333333",
                relief="flat",
                bd=0,
                highlightthickness=0,
                font=("Arial", 12, "bold"),
                width=20,
                height=2,
                cursor="hand2",
            ).grid(row=index // 2, column=index % 2, padx=8, pady=8)

    def build_results(self):
        header = tk.Frame(self.results_frame, bg=HEADER, height=105)
        header.pack(fill="x")
        header.pack_propagate(False)
        self.results_heading = tk.Label(
            header,
            text="STUDENT RESULTS",
            bg=HEADER,
            fg="white",
            font=("Avenir Next", 30, "bold"),
        )
        self.results_heading.pack(expand=True)

        body = tk.Frame(self.results_frame, bg=BACKGROUND)
        body.pack(fill="both", expand=True)

        card_canvas = tk.Canvas(
            body, width=660, height=470, bg=BACKGROUND, highlightthickness=0
        )
        card_canvas.pack(expand=True)
        card_canvas.create_rectangle(10, 10, 650, 460, fill="#D8D2BE", outline="#D8D2BE")
        card_canvas.create_rectangle(0, 0, 640, 450, fill=CARD, outline=CARD)

        card = tk.Frame(card_canvas, bg=CARD)
        card_canvas.create_window(320, 225, width=590, height=420, window=card)
        card.grid_rowconfigure(0, weight=1)
        card.grid_columnconfigure(0, weight=1)

        text_frame = tk.Frame(card, bg=CARD)
        text_frame.grid(row=0, column=0, sticky="nsew", padx=14, pady=(10, 0))
        self.output = tk.Text(
            text_frame,
            wrap="word",
            font=("Arial", 11),
            bg=CARD,
            fg=INK,
            padx=12,
            pady=12,
            relief="flat",
        )
        scrollbar = tk.Scrollbar(text_frame, command=self.output.yview)
        self.output.config(yscrollcommand=scrollbar.set)
        self.output.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        controls = tk.Frame(card, bg=CARD)
        controls.grid(row=1, column=0, sticky="ew")
        tk.Button(
            controls,
            text="Back",
            command=self.show_home,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=("Arial", 12, "bold"),
            width=15,
            height=2,
        ).pack(side="left", padx=20, pady=(12, 24))
        tk.Button(
            controls,
            text="Quit",
            command=self.root.destroy,
            bg=BUTTON,
            fg="#333333",
            activebackground="#AFA797",
            activeforeground="#333333",
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=("Arial", 12, "bold"),
            width=12,
            height=1,
        ).pack(side="right", padx=20, pady=(12, 24))

    def show_home(self):
        self.home_frame.tkraise()

    def load_students(self):
        students = []
        with open(self.data_file, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if not lines:
            raise ValueError("studentMarks.txt is empty.")

        try:
            declared_count = int(lines[0])
        except ValueError:
            raise ValueError("The first line must contain the student count.")

        if len(lines) - 1 != declared_count:
            raise ValueError(
                f"Expected {declared_count} students, found {len(lines) - 1}."
            )

        for line_number, line in enumerate(lines[1:], 2):
            fields = [field.strip() for field in line.split(",")]
            if len(fields) != 6:
                raise ValueError("Line {} is not a valid student record.".format(line_number))

            code, name, cw1, cw2, cw3, exam = fields
            student = self.validate_student(code, name, cw1, cw2, cw3, exam)
            students.append(student)
        return students

    def validate_student(self, code, name, cw1, cw2, cw3, exam):
        code = code.strip()
        name = name.strip()
        try:
            code_number = int(code)
        except ValueError:
            raise ValueError("Student number must be a whole number.")
        if not 1000 <= code_number <= 9999:
            raise ValueError("Student number must be from 1000 to 9999.")
        if not name:
            raise ValueError("Student name cannot be empty.")

        marks = []
        for mark, maximum, label in (
            (cw1, 20, "Coursework 1"),
            (cw2, 20, "Coursework 2"),
            (cw3, 20, "Coursework 3"),
            (exam, 100, "Exam mark"),
        ):
            try:
                value = int(mark)
            except ValueError:
                raise ValueError("{} must be a whole number.".format(label))
            if value < 0 or value > maximum:
                raise ValueError("{} must be between 0 and {}.".format(label, maximum))
            marks.append(value)

        return {
            "code": code,
            "name": name,
            "cw1": marks[0],
            "cw2": marks[1],
            "cw3": marks[2],
            "exam": marks[3],
        }

    def save_students(self):
        with open(self.data_file, "w", encoding="utf-8", newline="") as file:
            file.write(str(len(self.students)) + "\n")
            for student in self.students:
                file.write("{},{},{},{},{},{}\n".format(
                    student["code"],
                    student["name"],
                    student["cw1"],
                    student["cw2"],
                    student["cw3"],
                    student["exam"],
                ))

    def percentage(self, student):
        coursework = student["cw1"] + student["cw2"] + student["cw3"]
        return (coursework + student["exam"]) / 160 * 100

    def coursework_total(self, student):
        return student["cw1"] + student["cw2"] + student["cw3"]

    def grade(self, student):
        percentage = self.percentage(student)
        if percentage >= 70:
            return "A"
        if percentage >= 60:
            return "B"
        if percentage >= 50:
            return "C"
        if percentage >= 40:
            return "D"
        return "F"

    def format_student(self, student):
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
            self.coursework_total(student),
            student["exam"],
            self.percentage(student),
            self.grade(student),
        )

    def show_records(self, title, students, summary=False):
        self.results_heading.config(text=title.upper())
        self.output.delete("1.0", "end")
        if not students:
            self.output.insert("end", "No student records found.")
            self.results_frame.tkraise()
            return

        sections = [self.format_student(student) for student in students]
        self.output.insert("end", "\n\n".join(sections))
        if summary:
            average = sum(self.percentage(student) for student in students) / len(students)
            summary_text = (
                "\n\nCLASS SUMMARY\n"
                "Total number of students: {}\n"
                "Average percentage mark: {:.2f}%"
            ).format(len(students), average)
            self.output.insert("end", summary_text)
        self.output.see("1.0")
        self.results_frame.tkraise()

    def view_all(self):
        self.show_records("All Student Records", self.students, True)

    def find_student(self, query):
        query = query.strip().casefold()
        for student in self.students:
            if query in (student["name"].casefold(), student["code"].casefold()):
                return student
        return None

    def view_individual(self):
        window = tk.Toplevel(self.root)
        window.title("Find Student")
        window.configure(bg=CARD)

        tk.Label(window, text="Name or student number:", bg=CARD).pack(pady=(12, 4))
        search = tk.Entry(window, width=30)
        search.pack(padx=20)
        search.focus_set()

        def search_now():
            student = self.find_student(search.get())
            if student is None:
                messagebox.showerror("Not Found", "No matching student was found.")
            else:
                window.destroy()
                self.show_records("Student Record", [student])

        tk.Button(
            window, text="Search", command=search_now, bg=BUTTON, fg="#333333",
            activebackground="#AFA797", activeforeground="#333333",
            relief="flat", bd=0, highlightthickness=0, width=16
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

    def sort_records(self):
        window = tk.Toplevel(self.root)
        window.title("Sort Records")
        window.configure(bg=CARD)

        direction = tk.StringVar(value="Ascending")
        ttk.Radiobutton(window, text="Ascending", variable=direction,
                        value="Ascending").pack(anchor="w", padx=25, pady=(12, 4))
        ttk.Radiobutton(window, text="Descending", variable=direction,
                        value="Descending").pack(anchor="w", padx=25)

        def apply_sort():
            descending = direction.get() == "Descending"
            sorted_students = sorted(
                self.students,
                key=lambda student: student["name"].casefold(),
                reverse=descending,
            )
            window.destroy()
            self.show_records(direction.get() + " Student Records", sorted_students)

        tk.Button(
            window, text="Sort", command=apply_sort, bg=BUTTON, fg="#333333",
            relief="flat", bd=0, highlightthickness=0, width=12
        ).pack(pady=12)

    def student_dialog(self, title, student=None):
        window = tk.Toplevel(self.root)
        window.title(title)
        window.configure(bg=CARD)
        window.resizable(False, False)

        fields = (
            ("Student number", "code"),
            ("Student name", "name"),
            ("Coursework 1", "cw1"),
            ("Coursework 2", "cw2"),
            ("Coursework 3", "cw3"),
            ("Exam mark", "exam"),
        )
        entries = {}
        for row, (label, key) in enumerate(fields):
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

    def add_student(self):
        window, entries = self.student_dialog("Add Student")

        def save_new_student():
            values = {key: entry.get() for key, entry in entries.items()}
            try:
                student = self.validate_student(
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
                messagebox.showerror("Invalid Student", str(error), parent=window)
                return
            window.destroy()
            messagebox.showinfo("Student Added", "The student was saved.", parent=self.root)
            self.view_all()

        tk.Button(
            window,
            text="Add Student",
            command=save_new_student,
            bg=BUTTON,
            fg="#333333",
            relief="flat",
            width=16,
        ).grid(row=6, column=0, columnspan=2, pady=12)

    def delete_student(self):
        window = tk.Toplevel(self.root)
        window.title("Delete Student")
        window.configure(bg=CARD)

        tk.Label(window, text="Name or student number:", bg=CARD).pack(
            pady=(12, 4)
        )
        search = tk.Entry(window, width=30)
        search.pack(padx=20)

        def remove_student():
            student = self.find_student(search.get())
            if student is None:
                messagebox.showerror(
                    "Not Found", "No matching student was found.", parent=window
                )
                return
            confirm = messagebox.askyesno(
                "Delete Student",
                "Delete {}?".format(student["name"]),
                parent=window,
            )
            if confirm:
                self.students.remove(student)
                self.save_students()
                window.destroy()
                messagebox.showinfo(
                    "Student Deleted", "The student was deleted.", parent=self.root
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

    def update_student(self):
        window = tk.Toplevel(self.root)
        window.title("Update Student")
        window.configure(bg=CARD)

        tk.Label(window, text="Name or student number:", bg=CARD).pack(
            pady=(12, 4)
        )
        search = tk.Entry(window, width=30)
        search.pack(padx=20)

        def open_edit_window():
            student = self.find_student(search.get())
            if student is None:
                messagebox.showerror(
                    "Not Found", "No matching student was found.", parent=window
                )
                return
            window.destroy()
            edit_window, entries = self.student_dialog("Update Student", student)

            def save_update():
                values = {key: entry.get() for key, entry in entries.items()}
                try:
                    updated = self.validate_student(
                        values["code"],
                        values["name"],
                        values["cw1"],
                        values["cw2"],
                        values["cw3"],
                        values["exam"],
                    )
                    if any(
                        item is not student and item["code"] == updated["code"]
                        for item in self.students
                    ):
                        raise ValueError("That student number already belongs to another student.")
                    index = self.students.index(student)
                    self.students[index] = updated
                    self.save_students()
                except ValueError as error:
                    messagebox.showerror(
                        "Invalid Student", str(error), parent=edit_window
                    )
                    return
                edit_window.destroy()
                messagebox.showinfo(
                    "Student Updated", "The student was updated.", parent=self.root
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
        data_file = find_data_file()
        root = tk.Tk()
        StudentManager(root)
        root.mainloop()
    except (FileNotFoundError, OSError, ValueError) as error:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Could Not Load Students", str(error), parent=root)
        root.destroy()


if __name__ == "__main__":
    main()