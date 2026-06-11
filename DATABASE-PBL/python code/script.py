import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="emanfidda",      # replace with your password
    database="PBL"                # replace with your database name
)
cursor = conn.cursor()

# ---------------- GUI ----------------
root = Tk()
root.title("Student Record Management System")
root.geometry("800x550")
root.configure(bg="#ecf0f1")

# Header
header = Frame(root, bg="#34495e", height=60)
header.pack(fill=X)

Label(
    header,
    text="Student Record Management System",
    font=("Calibri", 20, "bold"),
    bg="#34495e",
    fg="white"
).pack(pady=10)

# Input Frame
input_frame = LabelFrame(
    root,
    text="Student Information",
    font=("Arial", 11, "bold"),
    bg="#ecf0f1",
    padx=15,
    pady=10
)
input_frame.pack(pady=15)

Label(input_frame, text="Student ID:", bg="#ecf0f1").grid(row=0, column=0, padx=10, pady=8)
entry_id = Entry(input_frame, width=30)
entry_id.grid(row=0, column=1)

Label(input_frame, text="Student Name:", bg="#ecf0f1").grid(row=1, column=0, padx=10, pady=8)
entry_name = Entry(input_frame, width=30)
entry_name.grid(row=1, column=1)

Label(input_frame, text="CGPA:", bg="#ecf0f1").grid(row=2, column=0, padx=10, pady=8)
entry_cgpa = Entry(input_frame, width=30)
entry_cgpa.grid(row=2, column=1)

# ---------------- Functions ----------------
def clear_fields():
    entry_id.delete(0, END)
    entry_name.delete(0, END)
    entry_cgpa.delete(0, END)

def select_record(event):
    selected = tree.focus()
    values = tree.item(selected, "values")

    if values:
        clear_fields()
        entry_id.insert(0, values[0])
        entry_name.insert(0, values[1])
        entry_cgpa.insert(0, values[2])

def add_student():
    try:
        sid = entry_id.get()
        name = entry_name.get()
        cgpa = entry_cgpa.get()

        cursor.execute(
            "INSERT INTO Student (StudentID, Name, CGPA) VALUES (%s, %s, %s)",
            (sid, name, cgpa)
        )

        conn.commit()
        show_students()
        clear_fields()
        messagebox.showinfo("Success", "Student added successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_students():
    cursor.execute("SELECT StudentID, Name, CGPA FROM Student")
    rows = cursor.fetchall()

    for row in tree.get_children():
        tree.delete(row)

    for i, r in enumerate(rows):
        if i % 2 == 0:
            tree.insert("", END, values=r, tags=("even",))
        else:
            tree.insert("", END, values=r, tags=("odd",))

def update_student():
    try:
        sid = entry_id.get()
        name = entry_name.get()
        cgpa = entry_cgpa.get()

        cursor.execute(
            "UPDATE Student SET Name=%s, CGPA=%s WHERE StudentID=%s",
            (name, cgpa, sid)
        )

        conn.commit()
        show_students()
        clear_fields()
        messagebox.showinfo("Updated", "Student updated successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def delete_student():
    try:
        sid = entry_id.get()

        cursor.execute(
            "DELETE FROM Student WHERE StudentID=%s",
            (sid,)
        )

        conn.commit()
        show_students()
        clear_fields()
        messagebox.showinfo("Deleted", "Student deleted successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- Buttons ----------------
btn_frame = Frame(root, bg="#ecf0f1")
btn_frame.pack(pady=10)

Button(
    btn_frame,
    text="➕ Add",
    width=15,
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    command=add_student
).grid(row=0, column=0, padx=5)

Button(
    btn_frame,
    text="📋 Show",
    width=15,
    bg="#2980b9",
    fg="white",
    font=("Arial", 10, "bold"),
    command=show_students
).grid(row=0, column=1, padx=5)

Button(
    btn_frame,
    text="✏ Update",
    width=15,
    bg="#f39c12",
    fg="white",
    font=("Arial", 10, "bold"),
    command=update_student
).grid(row=0, column=2, padx=5)

Button(
    btn_frame,
    text="🗑 Delete",
    width=15,
    bg="#c0392b",
    fg="white",
    font=("Arial", 10, "bold"),
    command=delete_student
).grid(row=0, column=3, padx=5)

# ---------------- Table ----------------
style = ttk.Style()
style.theme_use("clam")

style.configure("Treeview", rowheight=28, font=("Arial", 10))
style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

table_frame = Frame(root)
table_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

scrollbar = Scrollbar(table_frame)
scrollbar.pack(side=RIGHT, fill=Y)

tree = ttk.Treeview(
    table_frame,
    columns=("ID", "Name", "CGPA"),
    show="headings",
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=tree.yview)

tree.heading("ID", text="Student ID")
tree.heading("Name", text="Student Name")
tree.heading("CGPA", text="CGPA")

tree.column("ID", width=120, anchor=CENTER)
tree.column("Name", width=350, anchor=CENTER)
tree.column("CGPA", width=120, anchor=CENTER)

tree.tag_configure("even", background="#f7f7f7")
tree.tag_configure("odd", background="#e8f4ff")

tree.pack(fill=BOTH, expand=True)

tree.bind("<ButtonRelease-1>", select_record)

# Footer
footer = Label(
    root,
    text="Developed for Student Database Management",
    bg="#34495e",
    fg="white",
    font=("Arial", 9)
)
footer.pack(side=BOTTOM, fill=X)

# Load data on startup
show_students()

root.mainloop()

