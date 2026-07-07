import sqlite3

class BD:

    def __init__(self):
        self.conexao = sqlite3.connect("banco.db",check_same_thread=False)
        cursor = self.conexao.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute("CREATE TABLE IF NOT EXISTS empregados(cpf TEXT PRIMARY KEY, nome, salario, profissao, idade)")
        cursor.execute("CREATE TABLE IF NOT EXISTS atividades(id INTEGER PRIMARY KEY, cpf_empregado TEXT, titulo, descricao, situacao, FOREIGN KEY(cpf_empregado) REFERENCES empregados(cpf) ON DELETE CASCADE)")
        self.conexao.commit()
        cursor.close()
    
    def close(self):
        self.conexao.close()

    def inserir(self, cpf, nome, salario, profissao, idade):
        cursor = self.conexao.cursor()
        try:
            cursor.execute("INSERT INTO empregados(cpf, nome, salario, profissao, idade) VALUES (?,?,?,?,?)",(cpf, nome, salario, profissao, idade))

            if (cursor.rowcount > 0):
                id = cpf
            else:
                id = None
            
            self.conexao.commit()
            cursor.close()
            return id
        except:
            cursor.close()
            return None
        
    def inserirAtividade(self, cpf_empregado, titulo, descricao, situacao):
        cursor = self.conexao.cursor()
        try:
            cursor.execute("INSERT INTO atividades(cpf_empregado, titulo, descricao, situacao) VALUES (?,?,?,?)",(cpf_empregado, titulo, descricao, situacao))

            if (cursor.rowcount > 0):
                id = cursor.lastrowid
            else:
                id = None
            
            self.conexao.commit()
            cursor.close()
            return id
        except:
            cursor.close()
            return None
    
    def buscarTudo(self):
        cursor = self.conexao.cursor()
        cursor.execute('SELECT * FROM empregados')
        retorno = cursor.fetchall()
        cursor.close()
        return retorno
    
    def buscar(self, cpf):
        cursor = self.conexao.cursor()
       
        cursor.execute("SELECT * FROM empregados WHERE cpf = ?", (cpf,))
        retorno = cursor.fetchone()
        cursor.close()
        return retorno
    
    def buscarAtividades(self, cpf_empregado):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM atividades WHERE cpf_empregado = ?", (cpf_empregado,))
        retorno = cursor.fetchall()
        cursor.close()
        return retorno
    
    def buscarAtividade(self, id_atividade):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM atividades WHERE id = ?", (id_atividade,))
        retorno = cursor.fetchone()
        cursor.close()
        return retorno
    
    def deletar(self, cpf):
        cursor = self.conexao.cursor()
        
        cursor.execute(
            "DELETE FROM empregados WHERE cpf = ? RETURNING *", 
            (cpf,)
        )
        
        empregado = cursor.fetchone()  
        
        self.conexao.commit()
        cursor.close()
        
        return empregado
        
        
    def atualizar(self, cpf, nome, salario, profissao, idade):
        cursor = self.conexao.cursor()
        
        query = f"UPDATE empregados SET nome = ?, salario = ?, profissao = ?, idade = ? WHERE cpf = ?"
        cursor.execute(query, (nome, salario, profissao, idade, cpf))
        
        if (cursor.rowcount > 0):
            id = cpf
        else:
            id = None
        
        self.conexao.commit()
        cursor.close()
        
        return id
    
    def atualizarAtividade(self, id_atividade, situacao):
        cursor = self.conexao.cursor()
        
        query = f"UPDATE atividades SET situacao = ? WHERE id = ?"
        cursor.execute(query, (situacao, id_atividade))
        
        if (cursor.rowcount > 0):
            id = id_atividade
        else:
            id = None
        
        self.conexao.commit()
        cursor.close()
        
        return id
    