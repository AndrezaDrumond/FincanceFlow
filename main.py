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

print("Bem-vindo ao FinanceFlow!")
print("\n===== MENU PRINCIPAL =====")
print("1 - Cadastrar receita")
print("2 - Cadastrar despesa")
print("3 - Consultar saldo")
print("4 - Sair")

opcao = input("\nEscolha uma opção: ")


if opcao == "1":
    receita += float(input("Digite o valor da receita: R$ "))
    print("Receita cadastrada:", receita)
    
elif opcao == "2":
    despesa += float(input("Digite o valor da despesa: R$ "))
    print("Despesa cadastrada:", despesa)
    
elif opcao == "3":
    saldo = receita - despesa
    print("Seu saldo atual é: R$", saldo)