class User:
    # ⚠️ CORRIGIDO: Agora tem apenas dois underscores (__)
    def __init__(self, username, password): 
        self.username = username
        self.password = password

class UserModel:
    def __init__(self):
        # Usuários armazenados temporariamente em memória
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
        # Operação silenciosa de registro
        self.model.addUser(username, password)
        
    def login_check(self, username, password):
        """Método usado pela GUI para checar o login."""
        return self.model.authenticate(username, password)