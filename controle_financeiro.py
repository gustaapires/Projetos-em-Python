
# ==========================================
# SISTEMA DE CONTROLE FINANCEIRO PESSOAL
# Desenvolvido em Python
# ==========================================

transacoes = []


def adicionar_transacao():
    print("\n--- Nova Transação ---")

    descricao = input("Descrição: ")

    print("1 - Receita")
    print("2 - Despesa")

    tipo = input("Escolha o tipo: ")

    if tipo not in ["1", "2"]:
        print("Opção inválida!")
        return

    try:
        valor = float(input("Digite o valor: R$ ").replace(",", "."))

        if valor <= 0:
            print("O valor deve ser maior que zero!")
            return

    except ValueError:
        print("Digite um valor válido!")
        return

    transacao = {
        "descricao": descricao,
        "tipo": "Receita" if tipo == "1" else "Despesa",
        "valor": valor
    }

    transacoes.append(transacao)

    print("\nTransação cadastrada com sucesso!")


def listar_transacoes():
    print("\n--- Histórico de Transações ---")

    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    for indice, transacao in enumerate(transacoes, start=1):
        print(f"\n{indice}. {transacao['descricao']}")
        print(f"Tipo: {transacao['tipo']}")
        print(f"Valor: R$ {transacao['valor']:.2f}")


def mostrar_saldo():
    receitas = sum(
        t["valor"] for t in transacoes if t["tipo"] == "Receita"
    )

    despesas = sum(
        t["valor"] for t in transacoes if t["tipo"] == "Despesa"
    )

    saldo = receitas - despesas

    print("\n--- Resumo Financeiro ---")
    print(f"Total de receitas: R$ {receitas:.2f}")
    print(f"Total de despesas: R$ {despesas:.2f}")
    print(f"Saldo atual: R$ {saldo:.2f}")


def menu():
    while True:
        print("\n================================")
        print("    CONTROLE FINANCEIRO")
        print("================================")
        print("1 - Adicionar receita ou despesa")
        print("2 - Listar transações")
        print("3 - Consultar saldo")
        print("4 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            adicionar_transacao()

        elif opcao == "2":
            listar_transacoes()

        elif opcao == "3":
            mostrar_saldo()

        elif opcao == "4":
            print("\nEncerrando o sistema. Até mais!")
            break

        else:
            print("\nOpção inválida! Tente novamente.")


menu()
