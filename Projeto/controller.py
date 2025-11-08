class TaskController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def createTask(self, title, description):
        # Chama o model, que agora salva no MySQL
        task = self.model.addTask(title, description)
        # Mantém a exibição no console (TaskView) para debug
        if task:
            self.view.showTask(task)

    def listAllTasks(self):
        """Novo método: Apenas retorna a lista de tarefas do Model."""
        return self.model.listTasks()
    
    def generateReport(self):
        """Retorna os dados do relatório do Model."""
        return self.model.reportStatus()
    
    def displayReport(self):
        """Busca o relatório e repassa para a View de gráfico (TaskView)."""
        report_data = self.generateReport()
        self.view.showGraph(report_data)

    # O método showTasks original não será mais usado pela UI (app.py), 
    # pois a UI exibirá diretamente as tarefas.