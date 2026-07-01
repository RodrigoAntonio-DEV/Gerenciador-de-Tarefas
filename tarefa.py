import datetime

class Tarefa:
    # Este é o "molde" de uma tarefa
    
    def __init__(self, titulo):
        self.titulo = titulo
        self.concluida = False
        self.data_criacao = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    
    def concluir(self):
        self.concluida = True
    
    def para_dicionario(self):
        return {
            "titulo": self.titulo,
            "concluida": self.concluida,
            "data_criacao": self.data_criacao
        }
    
    def __str__(self):
        status = "✅" if self.concluida else "⏳"
        return f"{status} {self.titulo} (criada em {self.data_criacao})"