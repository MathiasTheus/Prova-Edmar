import mysql.connector

class Task:
    def __init__(self, id, title, description, status="Pendente"):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        
    def __str__(self):
        # Este método é útil para exibir a tarefa no console (como no view.py)
        return f"ID: {self.id}, Título: {self.title}, Descrição: {self.description}, Status: {self.status}"


class TaskModel:
    def __init__(self):
        # ⚠️ SUBSTITUA ESTES VALORES PELOS SEUS DADOS DO MYSQL
        self.db_config = {
            "host": "localhost",
            "user": "root",       
            "password": "Matheus15102002.l", 
            "database": "gerenciador_tarefas" # Certifique-se de que este banco de dados existe
        }
        self.create_table()     

    def get_connection(self):
        """Estabelece e retorna a conexão com o banco de dados."""
        return mysql.connector.connect(**self.db_config)
    
    def create_table(self):
        """Cria a tabela 'tarefas' se ela ainda não existir."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # A coluna 'id' é AUTO_INCREMENT para gerar IDs automaticamente.
            query = """
            CREATE TABLE IF NOT EXISTS tarefas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                status VARCHAR(50) DEFAULT 'Pendente'
            )
            """
            cursor.execute(query)
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Erro ao criar a tabela: {err}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    # --- Operações CRUD ---

    def addTask(self, title, description):
        """Insere uma nova tarefa no banco de dados (CREATE)."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = "INSERT INTO tarefas (title, description, status) VALUES (%s, %s, %s)"
            status = "Pendente"
            cursor.execute(query, (title, description, status))
            
            task_id = cursor.lastrowid # Pega o ID gerado pelo AUTO_INCREMENT
            conn.commit()
            
            return Task(task_id, title, description, status)
        except mysql.connector.Error as err:
            print(f"Erro ao adicionar tarefa: {err}")
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
    
    def listTasks(self):
        """Recupera todas as tarefas do banco de dados (READ)."""
        tasks_list = []
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = "SELECT id, title, description, status FROM tarefas"
            cursor.execute(query)
            
            tasks_data = cursor.fetchall()
            
            for id, title, description, status in tasks_data:
                tasks_list.append(Task(id, title, description, status))
        except mysql.connector.Error as err:
            print(f"Erro ao listar tarefas: {err}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
        return tasks_list
    
    def updateTask(self, id, status):
        """Atualiza o status de uma tarefa no banco de dados (UPDATE)."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = "UPDATE tarefas SET status = %s WHERE id = %s"
            cursor.execute(query, (status, id))
            
            rows_affected = cursor.rowcount
            conn.commit()
            return rows_affected > 0 # Retorna True se a tarefa foi atualizada
        except mysql.connector.Error as err:
            print(f"Erro ao atualizar tarefa: {err}")
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
        
    def deleteTask(self, id):
        """Deleta uma tarefa do banco de dados (DELETE)."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = "DELETE FROM tarefas WHERE id = %s"
            cursor.execute(query, (id,))
            
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Erro ao deletar tarefa: {err}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    def reportStatus(self):
        """Conta o número de tarefas por status usando o banco de dados."""
        report = {"Pendente": 0, "Concluída": 0, "Em Andamento": 0}
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Consulta SQL para agrupar e contar
            query = "SELECT status, COUNT(*) FROM tarefas GROUP BY status"
            cursor.execute(query)
            
            results = cursor.fetchall()
            
            for status, count in results:
                if status in report:
                    report[status] = count
        except mysql.connector.Error as err:
            print(f"Erro ao gerar relatório: {err}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
        return report