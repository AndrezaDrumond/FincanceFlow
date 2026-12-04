
import json
import os

if os.path.exists("dados.json"):
    with open("dados.json", "r") as arquivo:
        dados = json.load(arquivo)
else:
    dados = {"receitas": 0, "despesas": 0}

receita = dados["receitas"]
despesa = dados["despesas"]

print("================================")
print("          FINANCEFLOW")
print("  Sistema de Controle Financeiro")
print("================================")

while True:
    print("\n===== MENU PRINCIPAL =====")
    print("1 - Cadastrar receita")
    print("2 - Cadastrar despesa")
    print("3 - Consultar saldo")
    print("4 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        receita += float(input("Digite o valor da receita: R$ "))
        print("Receita cadastrada!")

    elif opcao == "2":
        despesa += float(input("Digite o valor da despesa: R$ "))
        print("Despesa cadastrada!")

    elif opcao == "3":
        saldo = receita - despesa
        print("Receitas: R$", receita)
        print("Despesas: R$", despesa)
        print("Saldo atual: R$", saldo)

    elif opcao == "4":
        print("Obrigado por usar o FinanceFlow!")
        break

    else:
        print("Opção inválida!")

    dados = {
        "receitas": receita,
        "despesas": despesa
    }

    with open("dados.json", "w") as arquivo:
        json.dump(dados, arquivo, indent=4)
