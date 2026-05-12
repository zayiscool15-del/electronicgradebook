# -------------------------------------
# Electronic Gradebook User Interface
# CSC 4488
# Author: Isaiah M. Anderson
# -------------------------------------

import tkinter as tk
from tkinter import messagebox

# -----------------------------
# AUTHENTICATION DATA
# -----------------------------

TeacherAccounts = {"mscarter": "gradebook"}

StudentAccounts = {
    "ebryant": "csc4488",
    "cakou": "csc4488",
    "ianderson": "csc4488",
    "jwilson": "csc4488",
    "kmiller": "csc4488"
}

ParentAccounts = {
    "parent_bryant": "parent1",
    "parent_kou": "parent1",
    "parent_anderson": "parent1",
    "parent_wilson": "parent1",
    "parent_miller": "parent1"
}

ParentStudentMap = {
    "parent_bryant": "ebryant",
    "parent_kou": "cakou",
    "parent_anderson": "ianderson",
    "parent_wilson": "jwilson",
    "parent_miller": "kmiller"
}

# -----------------------------
# GRADEBOOK DATA
# -----------------------------

Gradebook = {
    "ebryant": {"CSC 4488": {"HW1": 85, "HW2": 90}},
    "cakou": {"CSC 4488": {"HW1": 92, "HW2": 95}},
    "ianderson": {"CSC 4488": {"HW1": 78, "HW2": 82}},
    "jwilson": {"CSC 4488": {"HW1": 65, "HW2": 70}},
    "kmiller": {"CSC 4488": {"HW1": 88, "HW2": 84}},
}

# -----------------------------
# GRADE FUNCTIONS
# -----------------------------

def calculate_average(scores):
    return round(sum(scores) / len(scores), 2) if scores else 0

def letter_grade(avg):
    if avg >= 90: return "A"
    if avg >= 80: return "B"
    if avg >= 70: return "C"
    if avg >= 60: return "D"
    return "F"

# -----------------------------
# MAIN WINDOW
# -----------------------------

window = tk.Tk()
window.title("Ms. Carter's Electronic Gradebook")
window.geometry("500x380")

tk.Label(window, text="Carter's Electronic Gradebook",
         font=("Arial", 24, "bold")).pack(pady=20)

# -----------------------------
# TEACHER DASHBOARD
# -----------------------------

def OpenTeacherDashboard():
    dash = tk.Toplevel(window)
    dash.title("Teacher Dashboard")
    dash.geometry("900x500")

    tk.Label(dash, text="Teacher Dashboard",
             font=("Arial", 20, "bold")).pack(pady=10)

    main = tk.Frame(dash)
    main.pack()

    # Roll Call
    left = tk.Frame(main)
    left.grid(row=0, column=0, padx=20)

    tk.Label(left, text="Student Roll Call").pack()
    student_list = tk.Listbox(left, height=12)
    student_list.pack()

    for s in Gradebook:
        student_list.insert(tk.END, s)

    # Gradebook
    right = tk.Frame(main)
    right.grid(row=0, column=1, padx=20)

    tk.Label(right, text="CSC 4488 Assignments").pack()
    assignment_list = tk.Listbox(right, width=45, height=12)
    assignment_list.pack()

    summary = tk.Label(right, font=("Arial", 14))
    summary.pack(pady=10)

    tk.Label(right, text="Assignment Name").pack()
    assignment_entry = tk.Entry(right, width=30)
    assignment_entry.pack()

    tk.Label(right, text="Grade (0–100)").pack()
    grade_entry = tk.Entry(right)
    grade_entry.pack()

    def refresh():
        assignment_list.delete(0, tk.END)
        if not student_list.curselection():
            summary.config(text="")
            return

        student = student_list.get(student_list.curselection())
        data = Gradebook[student]["CSC 4488"]

        for a, g in data.items():
            assignment_list.insert(tk.END, f"{a} - {g}%")

        avg = calculate_average(data.values())
        summary.config(text=f"Average: {avg}%   Grade: {letter_grade(avg)}")

    def add_assignment():
        if not student_list.curselection():
            messagebox.showerror("Error", "Select a student")
            return

        name = assignment_entry.get().strip()
        try:
            grade = int(grade_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Grade must be numeric")
            return

        if not name or not (0 <= grade <= 100):
            messagebox.showerror("Error", "Invalid input")
            return

        student = student_list.get(student_list.curselection())
        Gradebook[student]["CSC 4488"][name] = grade
        assignment_entry.delete(0, tk.END)
        grade_entry.delete(0, tk.END)
        refresh()

    student_list.bind("<<ListboxSelect>>", lambda e: refresh())

    tk.Button(right, text="Add Assignment",
              width=20, command=add_assignment).pack(pady=5)

# -----------------------------
# STUDENT DASHBOARD
# -----------------------------

def OpenStudentDashboard(username):
    dash = tk.Toplevel(window)
    dash.title("Student Dashboard")
    dash.geometry("500x350")

    tk.Label(dash, text=f"Student Dashboard: {username}",
             font=("Arial", 18, "bold")).pack(pady=10)

    grades = Gradebook[username]["CSC 4488"]

    for a, g in grades.items():
        tk.Label(dash, text=f"{a}: {g}%").pack()

    avg = calculate_average(grades.values())
    tk.Label(dash, text=f"\nAverage: {avg}%").pack()
    tk.Label(dash, text=f"Letter Grade: {letter_grade(avg)}",
             font=("Arial", 14, "bold")).pack()

# -----------------------------
# PARENT DASHBOARD
# -----------------------------

def OpenParentDashboard(parent):
    student = ParentStudentMap[parent]
    dash = tk.Toplevel(window)
    dash.title("Parent Dashboard")
    dash.geometry("500x350")

    tk.Label(dash, text=f"Parent View: {student}",
             font=("Arial", 18, "bold")).pack(pady=10)

    grades = Gradebook[student]["CSC 4488"]

    for a, g in grades.items():
        tk.Label(dash, text=f"{a}: {g}%").pack()

    avg = calculate_average(grades.values())
    tk.Label(dash, text=f"\nAverage: {avg}%").pack()
    tk.Label(dash, text=f"Letter Grade: {letter_grade(avg)}",
             font=("Arial", 14, "bold")).pack()

# -----------------------------
# LOGIN WINDOW
# -----------------------------

def LoginWindow(title, accounts, on_success):
    login = tk.Toplevel(window)
    login.title(title)
    login.geometry("300x230")

    tk.Label(login, text=title, font=("Arial", 18)).pack(pady=10)

    tk.Label(login, text="Username").pack()
    user_entry = tk.Entry(login)
    user_entry.pack()

    tk.Label(login, text="Password").pack()
    pass_entry = tk.Entry(login, show="*")
    pass_entry.pack()

    def attempt():
        u = user_entry.get()
        p = pass_entry.get()
        if u in accounts and accounts[u] == p:
            login.destroy()
            on_success(u)
        else:
            messagebox.showerror("Error", "Invalid login")

    tk.Button(login, text="Login", command=attempt).pack(pady=10)

# -----------------------------
# MAIN BUTTONS
# -----------------------------

tk.Button(window, text="Teacher Login", width=25,
          command=lambda: LoginWindow("Teacher Login", TeacherAccounts,
                                      lambda u: OpenTeacherDashboard())).pack(pady=5)

tk.Button(window, text="Student Login", width=25,
          command=lambda: LoginWindow("Student Login", StudentAccounts,
                                      OpenStudentDashboard)).pack(pady=5)

tk.Button(window, text="Parent Login", width=25,
          command=lambda: LoginWindow("Parent Login", ParentAccounts,
                                      OpenParentDashboard)).pack(pady=5)

window.mainloop()
