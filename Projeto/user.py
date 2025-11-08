class User:
    def __init___(self, username, password):
        self.username = username
        self.password = password

class UserModel:
    def __init__(self):
        self.users = {}

    def addUser(self, username, password):
        self.users[username] = User(username, password)

    def authenticate(self, username, password):
        user = self.users.get(username)
        return user and user.password == password
    
class UserController:
    def __init__(self, model):
        self.model = model

    def register(self, username, password):
        self.model.addUser(username, password)
        print(f"Usuário {username} registrado!")

    def login(self, username, password):
        if self.model.authenticate(username, password):
            print("Login realizado com sucesso!")
        else:
            print("Falha no Login. Usuário ou senha incorretos.")