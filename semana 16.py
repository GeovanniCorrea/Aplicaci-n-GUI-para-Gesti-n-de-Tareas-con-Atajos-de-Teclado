import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas Pendientes")
        self.root.geometry("400x400")
        self.root.resizable(False, False)

        self.task_list = []

        # Entrada de nueva tarea
        self.task_entry = tk.Entry(root, font=('Arial', 14))
        self.task_entry.pack(pady=10)
        self.task_entry.focus()

        # Botones
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        self.add_btn = tk.Button(btn_frame, text="Añadir Tarea", width=15, command=self.add_task)
        self.add_btn.grid(row=0, column=0, padx=5)

        self.complete_btn = tk.Button(btn_frame, text="Marcar Completada", width=15, command=self.mark_completed)
        self.complete_btn.grid(row=0, column=1, padx=5)

        self.delete_btn = tk.Button(btn_frame, text="Eliminar Tarea", width=15, command=self.delete_task)
        self.delete_btn.grid(row=0, column=2, padx=5)

        # Lista de tareas
        self.task_listbox = tk.Listbox(root, font=('Arial', 12), selectmode=tk.SINGLE)
        self.task_listbox.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)

        # Vincular atajos de teclado
        root.bind('<Return>', lambda event: self.add_task())
        root.bind('<c>', lambda event: self.mark_completed())
        root.bind('<C>', lambda event: self.mark_completed())
        root.bind('<d>', lambda event: self.delete_task())
        root.bind('<D>', lambda event: self.delete_task())
        root.bind('<Delete>', lambda event: self.delete_task())
        root.bind('<Escape>', lambda event: self.root.quit())

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Campo vacío", "Escribe una tarea antes de añadirla.")

    def mark_completed(self):
        selected = self.task_listbox.curselection()
        if selected:
            index = selected[0]
            task = self.task_listbox.get(index)
            if not task.startswith("[✔] "):
                self.task_listbox.delete(index)
                self.task_listbox.insert(index, f"[✔] {task}")
        else:
            messagebox.showinfo("Sin selección", "Selecciona una tarea para marcarla como completada.")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            self.task_listbox.delete(selected[0])
        else:
            messagebox.showinfo("Sin selección", "Selecciona una tarea para eliminarla.")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
