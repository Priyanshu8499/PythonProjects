import tkinter as tk 
from tkinter import messagebox


students = {}   

def add_stu():
    roll = roll_entry.get()
    name = name_entry.get()
    age =  age_entry.get()
    course = course_entry.get()
    
    if roll in  students:
        messagebox.showerror("Error", "Student already exists")
    else:
        students[roll] = {"name": name,
                          "age": age, 
                          "course": course}
        messagebox.showinfo("Success", "Student added successfully")
        clear_entry()
            
def view_stu():
    if not students:
        messagebox.showinfo("Info", "No students records found.")
        return
    records = "\n".join([f"Roll: {r}, Name: {i["name"]}, Age: {i["age"]}, Course: {i["course"]}"
                         for r, i in students.items()])
    messagebox.showinfo("Student Records", records)
    
def search_stu():
    roll = roll_entry.get()
    if roll in students:
        info = students[roll]
        messagebox.showinfo("Found", f"Roll: {roll}, Name: {info['name']}, Age: {info['age']}, Course: {info['course']}")
        clear_entry()
    else:
        messagebox.showerror("Error", "Student not found.")
        clear_entry()
        
        
def update_stu():
    roll = roll_entry.get()
    if roll in students:
        students[roll] = {
            "name": name_entry.get() or students[roll]['name'],
            "age": age_entry.get() or students[roll]['age'],
            "course": course_entry.get() or students[roll]['course'],
        }
        messagebox.showinfo("Success", "Student updated successfully!")
    else:
        messagebox.showerror("Error", "Student not found.")
        
        
def delete_stu():
    roll = roll_entry.get()
    if roll in students:
        del students[roll]
        messagebox.showinfo("Success", "Student deleted successfully!")
        clear_entry()
    else:
        messagebox.showerror("Error", "Student not found.")
        
        
        
def clear_entry():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    
    
    
#GUI Setup
root = tk.Tk()
root.title("Student Management System")

tk.Label(root, text="Roll Number").grid(row=0, column=0)
tk.Label(root, text="Age").grid(row=2, column=0)
tk.Label(root, text="Name").grid(row=1, column=0)
tk.Label(root, text="Course").grid(row=3, column=0)

roll_entry = tk.Entry(root)
name_entry = tk.Entry(root)
age_entry = tk.Entry(root)
course_entry = tk.Entry(root)


roll_entry.grid(row=0, column=1)
name_entry.grid(row=1, column=1)
age_entry.grid(row=2, column=1)
course_entry.grid(row=3, column=1)

tk.Button(root, text="Add", command=add_stu).grid(row=4, column=0)
tk.Button(root, text="View", command=view_stu).grid(row=4, column=1)
tk.Button(root, text="Search", command=search_stu).grid(row=5, column=0)
tk.Button(root, text="Update", command=update_stu).grid(row=5, column=1)
tk.Button(root, text="Delete", command=delete_stu).grid(row=6, column=0)
tk.Button(root, text="Clear", command=clear_entry).grid(row=6, column=1)


root.mainloop()