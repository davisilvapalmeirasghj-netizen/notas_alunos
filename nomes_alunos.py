alunos = []

while True:

    nome_aluno = input("Insira o nome do aluno: ")
    alunos.append(nome_aluno)

    while True:
        prosseguir = input("Deseja continuar? 0 - Não, 1 - Sim: ")

        if prosseguir == "0" or prosseguir == "1":
            break

        print("Opção inválida! Digite apenas 0 ou 1.")

    if prosseguir == "0":
        break

print("\nAlunos cadastrados:")

for aluno in alunos:
    print(aluno)