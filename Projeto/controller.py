class TaskController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def createTask(self, title, description):
        task = self.model.addTask(title, description)
        self.view.showTask(task)

    def showTasks(self):
        tasks = self.model.listTasks()
        self.view.showTaskList(tasks)