import matplotlib.pyplot as plot

class TaskView:
    def showTask(task):
        print("Tarefa Criada:", task)

    def showTaskList(tasks):
        if not tasks:
            print("Nenhuma tarefa encontrada!")
        else:
            for t in tasks:
                print(t)

    def showGraph(report):
        status = list(report.keys())
        values = list(report.values())

        plot.bar(status, values)
        plot.title("Relatório de Tarefas")
        plot.xlabel("Status")
        plot.ylabel("Quantidade")
        plot.show()