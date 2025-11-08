import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plot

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

        self.taskListArea = tk.Text(root, height=10, width=40)
        self.taskListArea.pack()

    def addTask(self):
        title = self.titleEntry.get()
        desc = self.descEntry.get()

        if title:
            self.controller.createTask(title, desc)
            messagebox.showinfo("Sucesso","Tarefa Adicionada")
            self.titleEntry.delete(0, tk.END)
            self.descEntry.delete(0, tk.END)
        else:
            messagebox.showwarning("Erro")