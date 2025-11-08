class Task:
    def __init__(self, id, title, description, status="Pendente"):
        self.id = id
        self.title = title
        self.description = description
        self.status = status

class TaskModel:
    def __init__(self):
        self.tasks = []
        self.counter = 1

    def addTask(self, title, description):
        task = Task(self.counter, title, description)
        self.tasks.append(task)
        self.counter += 1
        return task
    
    def listTasks(self):
        return self.tasks
    
    def updateTask(self, id, status):
        for task in self.tasks:
            if task.id == id:
                task.status = status
                return task
            return None
        
    def deleteTask(self, id):
        self.tasks = [t for t in self.tasks if t.id != id]

    def reportStatus(self):
        report = {"Pendente":0, "Concluída":0, "Em Andamento":0}
        for t in self.tasks:
            if t.status in report:
                report[t.status] += 1
        return report