from datetime import datetime

alunos = []

while True:

    nome = input("Insira o nome do aluno: ")

    while True:
        telefone = input("Insira o telefone (9 dígitos): ")

        if telefone.isdigit() and len(telefone) == 9:
            break

        print("Telefone inválido! Digite apenas 9 números.")

    endereco = input("Insira o endereço: ")

    while True:
        data_nascimento = input(
            "Insira a data de nascimento (somente números - DDMMAAAA): "
        )

        if data_nascimento.isdigit() and len(data_nascimento) == 8:

            dia = data_nascimento[:2]
            mes = data_nascimento[2:4]
            ano = data_nascimento[4:]

            data_formatada = f"{dia}-{mes}-{ano}"

            try:
                datetime.strptime(data_formatada, "%d-%m-%Y")
                break
            except ValueError:
                print("Data inválida!")
        else:
            print("Digite exatamente 8 números.")

    while True:
        matricula = input("Insira a matrícula (5 dígitos): ")

        if matricula.isdigit() and len(matricula) == 5:
            break

        print("Matrícula inválida! Digite apenas 5 números.")

    aluno = {
        "nome": nome,
        "telefone": telefone,
        "endereco": endereco,
        "data_nascimento": data_formatada,
        "matricula": matricula
    }

    alunos.append(aluno)

    while True:
        prosseguir = input("Deseja continuar? 0 - Não, 1 - Sim: ")

        if prosseguir in ("0", "1"):
            break

        print("Opção inválida! Digite apenas 0 ou 1.")

    if prosseguir == "0":
        break

print("\n=== ALUNOS CADASTRADOS ===")

for aluno in alunos:
    print("\n------------------------")
    print("Nome:", aluno["nome"])
    print("Telefone:", aluno["telefone"])
    print("Endereço:", aluno["endereco"])
    print("Data de Nascimento:", aluno["data_nascimento"])
    print("Matrícula:", aluno["matricula"])