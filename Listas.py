# ==========================================
# 1. NOSSAS FUNÇÕES (Ensinando o Python primeiro)
# ==========================================
def exibir_tarefas(lista_de_tarefas):
    print("--- SUAS TAREFAS DO DIA ---")
    if len(lista_de_tarefas) == 0:
        print("Nenhuma tarefa cadastrada ainda.")
    else:
        for numero, tarefa in enumerate(lista_de_tarefas, 1):
            print(f"[{numero}] {tarefa}")
    print("---------------------------\n")        

# ==========================================
# 2. INÍCIO DO PROGRAMA
# ==========================================
print("==================================")
print("   MEU GERENCIADOR DE TAREFAS     ")
print("==================================")
print("Dica: Digite 'sair' para encerrar ou 'remover' para apagar.\n")

tarefas = []

# Carregando tarefas antigas
try:
    with open("minhas_tarefas.txt", "r") as arquivo:
        for linha in arquivo:
            tarefa_limpa = linha.strip()
            tarefas.append(tarefa_limpa)

    print(f"Sucesso! Carregamos {len(tarefas)} tarefas antigas.\n")

except FileNotFoundError:
    print("Nenhum arquivo antigo encontrado. Começando do zero!\n")

# ==========================================
# 3. MOTOR PRINCIPAL
# ==========================================
while True:
    exibir_tarefas(tarefas)
    comando = input("Digite a tarefa (ou 'sair' / 'remover'): ")

    if comando == 'sair':
        print("Salvando e encerrando... \n")
        break

    elif comando == 'remover':
        numero_digitado = int(input("Qual número você quer apagar? "))
        tarefa_apagada = tarefas.pop(numero_digitado - 1)
        print(f"A tarefa '{tarefa_apagada}' foi excluída com sucesso!")
    else:
        tarefas.append(comando)
        print("Tarefa adicionada com sucesso!\n")

# ==========================================
# 4. SALVANDO NO COMPUTADOR
# ==========================================

with open("minhas_tarefas.txt", "w") as arquivo:
    for tarefa in tarefas:
        arquivo.write(tarefa + "\n")

print("Tudo salvo no seu computador com sucesso!")