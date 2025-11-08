# view.py (Sem alterações necessárias para a funcionalidade básica)
import matplotlib.pyplot as plot

class TaskView:
    def showTask(task):
        # Exibe a tarefa criada no console (útil para debug)
        print("Tarefa Criada:", task)

    def showTaskList(tasks):
        # Este método agora é redundante, mas pode ser mantido para debug no console.
        if not tasks:
            print("Nenhuma tarefa encontrada!")
        else:
            print("--- Lista de Tarefas (Console Debug) ---")
            for t in tasks:
                print(t)

    def showGraph(report):
        status = list(report.keys())
        values = list(report.values())

        # ... (código para gerar o gráfico, que está correto)
        plot.bar(status, values)
        plot.title("Relatório de Tarefas")
        plot.xlabel("Status")
        plot.ylabel("Quantidade")
        plot.savefig("task_report.png") # Adicionei savefig para ver o resultado em ambientes sem 'show()'