import tkinter as tk
from tkinter import simpledialog, messagebox

# ---------------- Data Storage ----------------
students = {}

# ---------------- File Operations ----------------
def save_to_file():
    with open("students.txt", "w") as f:
        for roll, (name, marks) in students.items():
            f.write(f"{roll}*{name}*{' '.join(map(str, marks))}\n")
    messagebox.showinfo("Success", "Data saved to students.txt")

def load_from_file():
    try:
        students.clear()
        with open("students.txt", "r") as f:
            for line in f:
                parts = line.strip().split("*")
                if len(parts) != 3:
                    continue
                roll, name, marks = parts
                students[roll] = (name, list(map(int, marks.split())))
        messagebox.showinfo("Success", "Data loaded successfully")
        display_students()
    except FileNotFoundError:
        messagebox.showerror("Error", "students.txt file not found")

# ---------------- Input ----------------
def new_input():
    num = simpledialog.askinteger("Input", "Enter number of students:")
    if not num:
        return

    for _ in range(num):
        roll = simpledialog.askstring("Input", "Enter student roll number:")
        name = simpledialog.askstring("Input", "Enter student name:")
        subjects = simpledialog.askinteger(
            "Input", f"Enter number of subjects for {roll}:"
        )

        if not roll or not name or not subjects:
            continue

        marks = []
        for i in range(subjects):
            subject = simpledialog.askstring(
                "Input", f"Enter subject {i+1} name:"
            )
            mark = simpledialog.askinteger(
                "Marks", f"Enter marks for {subject}:"
            )
            if mark is not None:
                marks.append(mark)

        students[roll] = (name, marks)

    display_students()

# ---------------- Display ----------------
def display_students():
    output.delete("1.0", tk.END)

    if not students:
        output.insert(tk.END, "No student data available.\n")
        return

    for roll, (name, marks) in students.items():
        output.insert(tk.END, f"{roll} ({name})\n")
        for i, m in enumerate(marks):
            output.insert(tk.END, f"  Subject {i+1}: {m}\n")
        output.insert(tk.END, "\n")

    display_high_scores()
    display_highest_mark()

def display_high_scores():
    output.insert(tk.END, "=== Students who scored above 90 ===\n")
    high_scorers = [
        roll for roll, (_, marks) in students.items()
        if any(m > 90 for m in marks)
    ]

    if high_scorers:
        for roll in high_scorers:
            output.insert(tk.END, f"{roll}\n")
    else:
        output.insert(tk.END, "None\n")
    output.insert(tk.END, "\n")

# ---------------- Recursion ----------------
def find_highest(marks):
    if len(marks) == 1:
        return marks[0]
    return max(marks[0], find_highest(marks[1:]))

def display_highest_mark():
    all_marks = [m for (_, marks) in students.values() for m in marks]
    if all_marks:
        highest = find_highest(all_marks)
        output.insert(tk.END, "=== Highest Mark ===\n")
        output.insert(tk.END, f"{highest}\n\n")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Student Marks Management System")
root.geometry("600x500")

tk.Button(root, text="New Input", command=new_input, width=20).pack(pady=5)
tk.Button(root, text="Save to File", command=save_to_file, width=20).pack(pady=5)
tk.Button(root, text="Load from File", command=load_from_file, width=20).pack(pady=5)

output = tk.Text(root, width=70, height=20)
output.pack(pady=10)

root.mainloop()