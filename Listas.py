print("--- Meu Gerenciador de Tarefas ---")
print("Dica: Digite 'sair' a qualquer momento para encerrar.\n")

tarefas = []

try:
    with open("minhas_tarefas.txt", "r") as arquivo:
        for linha in arquivo:
            tarefa_limpa = linha.strip()
            tarefas.append(tarefa_limpa)

    print(f"Sucesso! Carregamos {len(tarefas)} tarefas antigas.\n")

except FileNotFoundError:
    print("Nenhum arquivo antigo encontrado. Começando do zero!\n")

while True:
    nova_tarefa = input("Digite a tarefa: ")
    if nova_tarefa == 'sair':
        print("Encerrando a anotação de tarefas...\n")
        break

    else:
        tarefas.append(nova_tarefa)
        print("Tarefa adicionada com sucesso!\n")

print("--- SUAS TAREFAS DO DIA ---")
for tarefa in tarefas:
    print(f"Você tem a seguinte tarefa: {tarefa}")

with open("minhas_tarefas.txt", "w") as arquivo:
    for tarefa in tarefas:
        arquivo.write(tarefa + "\n")

print("Tudo salvo no seu computador com sucesso!")

def exibir_tarefa(lista_de_tarefas):
    print("--- SUAS TAREFAS DO DIA ---")
    for tarefa in lista_de_tarefas:
        print(f"Você tem a seguinte tarefa: {tarefa}")

minhas_tarefas = ["Comprar Leite", "Pagar Contas", "Estudar Python"]

exibir_tarefa(minhas_tarefas)