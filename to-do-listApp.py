import tkinter as tk
from tkinter import messagebox, simpledialog


class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Management App")
        self.root.geometry("600x550")
        self.root.config(bg="#f0f0f0")

        self.tasks = []
        self.task_counter = 0
        self.total_tasks_to_add = 0

        # Title Label
        title_label = tk.Label(
            root,
            text="TASK MANAGEMENT APP",
            font=("Arial", 20, "bold"),
            bg="#4CAF50",
            fg="white",
            pady=15
        )
        title_label.pack(fill=tk.X)

        # Initial Setup Frame
        self.setup_frame = tk.Frame(root, bg="#f0f0f0")
        self.setup_frame.pack(pady=20, padx=20, fill=tk.X)

        tk.Label(
            self.setup_frame,
            text="How many tasks do you want to add?",
            font=("Arial", 13, "bold"),
            bg="#f0f0f0"
        ).grid(row=0, column=0, padx=5, pady=10, sticky=tk.W)

        self.task_count_entry = tk.Entry(
            self.setup_frame,
            font=("Arial", 12),
            width=10
        )
        self.task_count_entry.grid(row=0, column=1, padx=5, pady=10)

        self.start_btn = tk.Button(
            self.setup_frame,
            text="Start Adding Tasks",
            command=self.start_adding_tasks,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            width=20
        )
        self.start_btn.grid(row=0, column=2, padx=10, pady=10)

        # Task Input Frame (Hidden initially)
        self.input_frame = tk.Frame(root, bg="#f0f0f0")

        self.task_label = tk.Label(
            self.input_frame,
            text="",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        )
        self.task_label.grid(row=0, column=0, padx=5, pady=10, sticky=tk.W)

        self.task_entry = tk.Entry(
            self.input_frame,
            font=("Arial", 12),
            width=30
        )
        self.task_entry.grid(row=0, column=1, padx=5, pady=10)
        self.task_entry.bind('<Return>', lambda e: self.add_initial_task())

        self.add_initial_btn = tk.Button(
            self.input_frame,
            text="Add Task",
            command=self.add_initial_task,
            bg="#2196F3",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15
        )
        self.add_initial_btn.grid(row=0, column=2, padx=10, pady=10)

        # Frame for task list (Hidden initially)
        self.list_frame = tk.Frame(root, bg="#f0f0f0")

        tk.Label(
            self.list_frame,
            text="Your Tasks:",
            font=("Arial", 14, "bold"),
            bg="#f0f0f0"
        ).pack(anchor=tk.W, pady=(0, 5))

        # Scrollbar for listbox
        scrollbar = tk.Scrollbar(self.list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Listbox to display tasks
        self.task_listbox = tk.Listbox(
            self.list_frame,
            font=("Arial", 12),
            selectmode=tk.SINGLE,
            height=12,
            yscrollcommand=scrollbar.set,
            bg="white",
            selectbackground="#4CAF50"
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)

        # Frame for buttons (Hidden initially)
        self.button_frame = tk.Frame(root, bg="#f0f0f0")

        btn_style = {"font": ("Arial", 11, "bold"), "width": 12, "height": 2}

        add_btn = tk.Button(
            self.button_frame,
            text="➕ Add Task",
            command=self.add_task,
            bg="#4CAF50",
            fg="white",
            **btn_style
        )
        add_btn.grid(row=0, column=0, padx=5, pady=5)

        update_btn = tk.Button(
            self.button_frame,
            text="✏️ Update Task",
            command=self.update_task,
            bg="#2196F3",
            fg="white",
            **btn_style
        )
        update_btn.grid(row=0, column=1, padx=5, pady=5)

        delete_btn = tk.Button(
            self.button_frame,
            text="🗑️ Delete Task",
            command=self.delete_task,
            bg="#f44336",
            fg="white",
            **btn_style
        )
        delete_btn.grid(row=0, column=2, padx=5, pady=5)

        view_btn = tk.Button(
            self.button_frame,
            text="👁️ View All",
            command=self.view_tasks,
            bg="#FF9800",
            fg="white",
            **btn_style
        )
        view_btn.grid(row=0, column=3, padx=5, pady=5)

        exit_btn = tk.Button(
            self.button_frame,
            text="❌ Exit",
            command=self.exit_app,
            bg="#9E9E9E",
            fg="white",
            **btn_style
        )
        exit_btn.grid(row=1, column=1, columnspan=2, padx=5, pady=5)

        for i in range(4):
            self.button_frame.columnconfigure(i, weight=1)

        # Task count label
        self.count_label = tk.Label(
            root,
            text="Total Tasks: 0",
            font=("Arial", 11),
            bg="#f0f0f0"
        )

    def start_adding_tasks(self):
        """Start the task adding process"""
        try:
            total = int(self.task_count_entry.get())
            if total < 0:
                messagebox.showerror("Error", "Please enter a positive number!")
                return

            self.total_tasks_to_add = total
            self.task_counter = 0

            # Hide setup frame
            self.setup_frame.pack_forget()

            if total == 0:
                # Skip to main interface
                self.show_main_interface()
                messagebox.showinfo("Info", "You can add tasks anytime using the Add button!")
            else:
                # Show input frame
                self.input_frame.pack(pady=20, padx=20, fill=tk.X)
                self.update_task_prompt()
                self.task_entry.focus()

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")

    def update_task_prompt(self):
        """Update the task input prompt"""
        self.task_label.config(text=f"Enter Task {self.task_counter + 1}:")

    def add_initial_task(self):
        """Add a task during initial setup"""
        task = self.task_entry.get().strip()

        if not task:
            messagebox.showwarning("Warning", "Task name cannot be empty!")
            return

        self.tasks.append(task)
        self.task_entry.delete(0, tk.END)
        self.task_counter += 1

        if self.task_counter < self.total_tasks_to_add:
            self.update_task_prompt()
            self.task_entry.focus()
        else:
            # All tasks added, show main interface
            self.input_frame.pack_forget()
            self.show_main_interface()
            messagebox.showinfo("Success", f"{len(self.tasks)} task(s) added successfully!")

    def show_main_interface(self):
        """Show the main task management interface"""
        self.list_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        self.button_frame.pack(pady=10, padx=20, fill=tk.X)
        self.count_label.pack(pady=5)
        self.refresh_listbox()

    def refresh_listbox(self):
        """Refresh the task listbox display"""
        self.task_listbox.delete(0, tk.END)
        for i, task in enumerate(self.tasks, 1):
            self.task_listbox.insert(tk.END, f"{i}. {task}")
        self.count_label.config(text=f"Total Tasks: {len(self.tasks)}")

    def add_task(self):
        """Add a new task"""
        task = simpledialog.askstring("Add Task", "Enter the task name:")
        if task and task.strip():
            self.tasks.append(task.strip())
            self.refresh_listbox()
            messagebox.showinfo("Success", f"Task '{task}' added successfully!")
        elif task is not None:
            messagebox.showwarning("Warning", "Task name cannot be empty!")

    def update_task(self):
        """Update selected task"""
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to update!")
            return

        index = selected[0]
        old_task = self.tasks[index]
        new_task = simpledialog.askstring("Update Task", f"Update task '{old_task}':", initialvalue=old_task)

        if new_task and new_task.strip():
            self.tasks[index] = new_task.strip()
            self.refresh_listbox()
            messagebox.showinfo("Success", f"Task updated successfully!")
        elif new_task is not None:
            messagebox.showwarning("Warning", "Task name cannot be empty!")

    def delete_task(self):
        """Delete selected task"""
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return

        index = selected[0]
        task_name = self.tasks[index]
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{task_name}'?")

        if confirm:
            del self.tasks[index]
            self.refresh_listbox()
            messagebox.showinfo("Success", "Task deleted successfully!")

    def view_tasks(self):
        """View all tasks in a message box"""
        if not self.tasks:
            messagebox.showinfo("Tasks", "No tasks available!")
        else:
            task_list = "\n".join([f"{i}. {task}" for i, task in enumerate(self.tasks, 1)])
            messagebox.showinfo("All Tasks", f"Total Tasks: {len(self.tasks)}\n\n{task_list}")

    def exit_app(self):
        """Exit the application with confirmation"""
        confirm = messagebox.askyesno("Exit", "Are you sure you want to exit the application?")
        if confirm:
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()