import tkinter as tk
from tkinter import messagebox
# Importar matplotlib aqui não é necessário se você estiver usando o view.py para plotar
# import matplotlib.pyplot as plot 

class LoginApp:
    def __init__(self, root, user_controller, task_manager_starter):
        self.root = root
        self.controller = user_controller
        self.task_manager_starter = task_manager_starter 

        self.root.title("Login / Registro")

        self.username_label = tk.Label(root, text="Usuário:")
        self.username_label.pack(pady=5)
        self.username_entry = tk.Entry(root)
        self.username_entry.pack(pady=5)

        self.password_label = tk.Label(root, text="Senha:")
        self.password_label.pack(pady=5)
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack(pady=5)

        self.login_button = tk.Button(root, text="Entrar", command=self.login)
        self.login_button.pack(pady=10)

        self.register_button = tk.Button(root, text="Registrar", command=self.register)
        self.register_button.pack(pady=5)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # Chama o controller para checar as credenciais
        if self.controller.login_check(username, password): 
            messagebox.showinfo("Sucesso", "Login realizado com sucesso!")
            self.root.destroy() # Fecha a janela de login
            self.task_manager_starter() # Inicia a aplicação de tarefas
        else:
            messagebox.showerror("Erro", "Falha no Login. Usuário ou senha incorretos.")

    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username and password:
            self.controller.register(username, password)
            messagebox.showinfo("Registro", f"Usuário {username} registrado!")
        else:
            messagebox.showwarning("Erro", "Usuário e Senha são obrigatórios para registro.")


class TaskApp:
    def __init__(self, root, controller):
        self.controller = controller
        self.root = root
        self.root.title("Gerenciador de Tarefas")

        self.titleLabel = tk.Label(root, text ="Título da Tarefa: ")
        self.titleLabel.pack()
        self.titleEntry = tk.Entry(root)
        self.titleEntry.pack()

        self.descLabel = tk.Label(root, text="Descrição: ")
        self.descLabel.pack()
        self.descEntry = tk.Entry(root)
        self.descEntry.pack()

        self.addButton = tk.Button(root, text="Adicionar Tarefa", command=self.addTask)
        self.addButton.pack()

        self.listButton = tk.Button(root, text="Listar Tarefas", command=self.listTasks)
        self.listButton.pack()

        self.reportButton = tk.Button(root, text="Gerar Relatório", command=self.showReport)
        self.reportButton.pack()

        self.taskListArea = tk.Text(root, height=10, width=55)
        self.taskListArea.pack()

    def addTask(self):
        title = self.titleEntry.get()
        desc = self.descEntry.get()

        if title:
            self.controller.createTask(title, desc)
            messagebox.showinfo("Sucesso","Tarefa Adicionada com sucesso ao banco de dados!")
            self.titleEntry.delete(0, tk.END)
            self.descEntry.delete(0, tk.END)
            self.listTasks() 
        else:
            messagebox.showwarning("Erro", "O título da tarefa não pode ser vazio.")

    def listTasks(self):
        tasks = self.controller.listAllTasks()
        
        self.taskListArea.delete("1.0", tk.END)
        
        header = "ID | TÍTULO (máx. 15) | STATUS\n"
        separator = "-------------------------------------------------------\n"
        self.taskListArea.insert(tk.END, header)
        self.taskListArea.insert(tk.END, separator)

        if tasks:
            for t in tasks:
                title_display = (t.title[:15] + '...') if len(t.title) > 15 else t.title
                self.taskListArea.insert(tk.END, f"{t.id:<2} | {title_display:<18} | {t.status}\n")
        else:
            self.taskListArea.insert(tk.END, "Nenhuma tarefa encontrada no banco de dados.\n")

    def showReport(self):
        self.controller.displayReport()