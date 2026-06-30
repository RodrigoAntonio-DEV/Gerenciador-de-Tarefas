
from gerenciador import GerenciadorTarefas

def menu():
    g = GerenciadorTarefas()
    
    while True:
        print("\n=== GERENCIADOR DE TAREFAS ===")
        print("1. Adicionar tarefa")
        print("2. Ver tarefas")
        print("3. Marcar como concluída")
        print("4. Sair")
        
        opcao = input("Escolha: ")
        
        if opcao == "1":
            titulo = input("Nome da tarefa: ")
            g.adicionar(titulo)
        elif opcao == "2":
            g.listar()
        elif opcao == "3":
            g.listar()
            n = int(input("Número da tarefa: "))
            g.concluir_tarefa(n)
        elif opcao == "4":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()