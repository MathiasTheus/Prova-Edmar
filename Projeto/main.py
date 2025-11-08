# main.py (Conteúdo final, garantindo que o login funcione)

import tkinter as tk
from model import TaskModel
from view import TaskView
from controller import TaskController
from app import TaskApp, LoginApp 
from user import UserModel, UserController

def start_task_manager():
    """Função que inicializa a aplicação de gerenciamento de tarefas."""
    # A nova janela principal será a do gerenciador de tarefas
    task_root = tk.Tk() 
    task_root.title("Gerenciador de Tarefas - Principal")

    # Instanciando as classes do gerenciador de tarefas
    task_model = TaskModel() 
    task_view = TaskView()
    task_controller = TaskController(task_model, task_view)
    
    TaskApp(task_root, task_controller)
    
if __name__=="__main__":
    # A primeira janela (root) será a tela de Login
    login_root = tk.Tk()
    
    # 1. Configurar o sistema de usuário
    user_model = UserModel()
    user_controller = UserController(user_model)
    
    # (OPCIONAL) Pré-registra um usuário de teste
    user_controller.register("teste", "1234") 
    
    # 2. Inicia a tela de Login
    LoginApp(login_root, user_controller, start_task_manager)
    
    login_root.mainloop()