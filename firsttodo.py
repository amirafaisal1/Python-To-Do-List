import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To Do List")
root.geometry("400x650")
root.configure(bg='#e1c7ec')

def on_entry_click(event):
    if task_entry.get() == "Enter your task...":
        task_entry.delete(0, tk.END)
        task_entry.config(fg='black') 
        
def on_focusout(event):
    if task_entry.get() == '':
        task_entry.insert(0, "Enter your task...")
        task_entry.config(fg='gray')

def add_task(event=None):
    task = task_entry.get()
    if task and task != "Enter your task...":
        
        tasks_listbox.insert(tk.END, f"  ▢  {task}")
        task_entry.delete(0, tk.END)
        task_entry.insert(0, "Enter your task...")
        
        task_entry.config(fg='gray')
        root.focus() 

def delete_task():
    try:
        selected_index = tasks_listbox.curselection()[0]
        tasks_listbox.delete(selected_index)
    except IndexError:
        pass

def edit_task():
    try:
        selected_index = tasks_listbox.curselection()[0]
        full_text = tasks_listbox.get(selected_index)
        task_text = full_text.replace("  ▢  ", "").replace("  ✓  ", "")
        
        task_entry.delete(0, tk.END)
        task_entry.insert(0, task_text)
        task_entry.config(fg='black')
        
        tasks_listbox.delete(selected_index)
        task_entry.focus() 
    except IndexError:
        pass

def complete_task():
    try:
        selected_index = tasks_listbox.curselection()[0]
        current_text = tasks_listbox.get(selected_index)
        new_text = current_text.replace("▢", "✓")
        
        tasks_listbox.delete(selected_index)
        tasks_listbox.insert(selected_index, new_text)
        tasks_listbox.itemconfig(selected_index, fg='lightgray')
    except IndexError:
        pass
        
title_label = tk.Label(
    root, text="TO DO LIST", font=("Arial", 35, "bold"), 
    bg='#e1c7ec', fg='#fff9e6'
)
title_label.pack(pady=25)

task_entry = tk.Entry(
    root, font=("Arial", 14), bg='#fff9e6', fg='gray',
    highlightbackground="white", highlightthickness=3, bd=0
)
task_entry.insert(0, "Enter your task...")
task_entry.bind('<FocusIn>', on_entry_click)
task_entry.bind('<FocusOut>', on_focusout)

task_entry.bind('<Return>', add_task) 
task_entry.pack(pady=10, ipady=8, padx=40, fill='x')

tasks_listbox = tk.Listbox(
    root, font=("Arial", 15, "bold"), bg='#fff9e6', fg='#91bef8',
    selectbackground="#d8b4e2", highlightbackground="white", 
    highlightthickness=3, bd=0, activestyle='none'
)
tasks_listbox.pack(pady=10, padx=40, fill='both', expand=True)
#buttons
btn_frame = tk.Frame(root, bg='#e1c7ec')
btn_frame.pack(pady=30, padx=40, fill='x')
#complete button
complete_btn = tk.Button(
    btn_frame, text="✔", bg="#a6d17d", fg="white", 
    font=("Arial", 16, "bold"), bd=0, command=complete_task
)
complete_btn.pack(side=tk.LEFT, expand=True, fill='both', padx=5, ipady=10)
#edit button
edit_btn = tk.Button(
    btn_frame, text="✎", bg="#fdcb46", fg="white", 
    font=("Arial", 16, "bold"), bd=0, command=edit_task
)
edit_btn.pack(side=tk.LEFT, expand=True, fill='both', padx=5, ipady=10)
#delete button
delete_btn = tk.Button(
    btn_frame, text="✖", bg="#fa6255", fg="white", 
    font=("Arial", 16, "bold"), bd=0, command=delete_task
)
delete_btn.pack(side=tk.LEFT, expand=True, fill='both', padx=5, ipady=10)

root.mainloop()