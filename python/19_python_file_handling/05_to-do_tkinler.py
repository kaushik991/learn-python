import tkinter as tk
from tkinter import messagebox

FILENAME = "todo.txt"

# --- Functions ---

def load_tasks():
    task_list.delete(0, tk.END)
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            for line in f:
                task_list.insert(tk.END, line.strip())
    except FileNotFoundError:
        pass

def add_task():
    task = task_entry.get()
    if task:
        with open(FILENAME, "a", encoding="utf-8") as f:
            f.write("[ ] " + task + "\n")
        task_entry.delete(0, tk.END)
        load_tasks()
    else:
        messagebox.showwarning("Input Error", "Task cannot be empty.")

def mark_done():
    selected = task_list.curselection()
    if not selected:
        messagebox.showinfo("Select Task", "Please select a task to mark as done.")
        return

    index = selected[0]
    tasks = list(task_list.get(0, tk.END))

    if "[✓]" in tasks[index]:
        messagebox.showinfo("Already Done", "Task already marked as done.")
    else:
        tasks[index] = tasks[index].replace("[ ]", "[✓]")

        with open(FILENAME, "w", encoding="utf-8") as f:
            for task in tasks:
                f.write(task + "\n")

        load_tasks()

def delete_task():
    selected = task_list.curselection()
    if not selected:
        messagebox.showinfo("Select Task", "Please select a task to delete.")
        return

    index = selected[0]
    tasks = list(task_list.get(0, tk.END))
    tasks.pop(index)

    with open(FILENAME, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")

    load_tasks()

# --- GUI Setup ---

root = tk.Tk()
root.title("📝 My To-Do List")
root.geometry("500x500")
root.configure(bg="#f2f2f2")

title = tk.Label(root, text="To-Do List App", font=("Helvetica", 20, "bold"), bg="#f2f2f2", fg="#333")
title.pack(pady=10)

task_entry = tk.Entry(root, font=("Helvetica", 14), width=30, bd=2, relief="solid")
task_entry.pack(pady=10)

btn_frame = tk.Frame(root, bg="#f2f2f2")
btn_frame.pack(pady=5)

style = {
    "font": ("Helvetica", 12),
    "bg": "#4CAF50",
    "fg": "white",
    "padx": 10,
    "pady": 5,
    "bd": 0,
    "relief": "raised"
}

tk.Button(btn_frame, text="➕ Add Task", command=add_task, **style).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="✅ Mark as Done", command=mark_done, **style).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="🗑️ Delete Task", command=delete_task, **style).grid(row=0, column=2, padx=5)

frame_list = tk.Frame(root)
frame_list.pack(pady=10)

scrollbar = tk.Scrollbar(frame_list)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_list = tk.Listbox(frame_list, font=("Helvetica", 12), height=15, width=50, bd=2, relief="groove", yscrollcommand=scrollbar.set, selectbackground="#d1e7dd")
task_list.pack(side=tk.LEFT, fill=tk.BOTH)
scrollbar.config(command=task_list.yview)

# Initial load
load_tasks()
root.mainloop()
