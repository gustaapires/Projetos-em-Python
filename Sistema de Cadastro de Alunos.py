
# ==========================================
# SISTEMA DE CADASTRO DE ALUNOS
# Desenvolvido em Python
# ==========================================

alunos = []


def cadastrar_aluno():
    print("\n--- Cadastro de Aluno ---")

    nome = input("Nome do aluno: ")

    try:
        nota1 = float(input("Digite a primeira nota: "))
        nota2 = float(input("Digite a segunda nota: "))

        if not (0 <= nota1 <= 10 and 0 <= nota2 <= 10):
            print("As notas devem estar entre 0 e 10!")
            return

    except ValueError:
        print("Digite notas válidas!")
        return

    media = (nota1 + nota2) / 2

    if media >= 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    aluno = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "media": media,
        "situacao": situacao
    }

    alunos.append(aluno)

    print("\nAluno cadastrado com sucesso!")


def listar_alunos():
    print("\n--- Lista de Alunos ---")

    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    for aluno in alunos:
        print("\nNome:", aluno["nome"])
        print("Média:", f'{aluno["media"]:.2f}')
        print("Situação:", aluno["situacao"])


def pesquisar_aluno():
    print("\n--- Pesquisar Aluno ---")

    nome = input("Digite o nome do aluno: ").strip().lower()

    encontrado = False

    for aluno in alunos:
        if nome in aluno["nome"].lower():
            print("\nAluno encontrado!")
            print("Nome:", aluno["nome"])
            print("Média:", f'{aluno["media"]:.2f}')
            print("Situação:", aluno["situacao"])
            encontrado = True

    if not encontrado:
        print("Aluno não encontrado.")


def menu():
    while True:
        print("\n================================")
        print("    SISTEMA DE ALUNOS")
        print("================================")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Pesquisar aluno")
        print("4 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno()

        elif opcao == "2":
            listar_alunos()

        elif opcao == "3":
            pesquisar_aluno()

        elif opcao == "4":
            print("\nSistema encerrado!")
            break

        else:
            print("\nOpção inválida!")


menu()
