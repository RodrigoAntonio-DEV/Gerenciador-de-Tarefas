

import json
import os
from tarefa import Tarefa

class GerenciadorTarefas:
    
    def __init__(self):
        self.arquivo = "tarefas.json"
        self.tarefas = self.carregar()
    
    def adicionar(self, titulo):
        nova = Tarefa(titulo)
        self.tarefas.append(nova)
        self.salvar()
        print(f" Tarefa '{titulo}' adicionada!")
    
    def listar(self):
        if not self.tarefas:
            print("Nenhuma tarefa ainda.")
            return
        print("\n--- SUAS TAREFAS ---")
        for i, t in enumerate(self.tarefas, 1):
            print(f"{i}. {t}")
        print("")
    
    def concluir_tarefa(self, numero):
        if 1 <= numero <= len(self.tarefas):
            t = self.tarefas[numero - 1]
            t.concluir()
            self.salvar()
            print(f" '{t.titulo}' marcada como concluída!")
        else:
            print("Número inválido.")
    
    def salvar(self):
        with open(self.arquivo, "w") as f:
            dados = [t.para_dicionario() for t in self.tarefas]
            json.dump(dados, f, ensure_ascii=False, indent=2)
    
    def carregar(self):
        if not os.path.exists(self.arquivo):
            return []
        with open(self.arquivo, "r") as f:
            dados = json.load(f)
        tarefas = []
        for d in dados:
            t = Tarefa(d["titulo"])
            t.concluida = d["concluida"]
            t.data_criacao = d["data_criacao"]
            tarefas.append(t)
        return tarefas