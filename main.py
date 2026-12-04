
import json
import os

ARQUIVO = "dados.json"


# 1. Carregar os dados salvos
def carregar_dados():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            return {
                "receitas": float(dados.get("receitas", 0)),
                "despesas": float(dados.get("despesas", 0))
            }

        except (json.JSONDecodeError, ValueError, TypeError):
            print("Arquivo de dados inválido. Iniciando zerado.")

    return {"receitas": 0.0, "despesas": 0.0}


# 2. Salvar os dados
def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


# 3. Formatar valores em reais
def formatar_reais(valor):
    valor_formatado = f"{valor:,.2f}"
    valor_formatado = valor_formatado.replace(",", "X")
    valor_formatado = valor_formatado.replace(".", ",")
    valor_formatado = valor_formatado.replace("X", ".")
    return f"R$ {valor_formatado}"


# 4. Ler valores aceitando vírgula ou ponto
def ler_valor(mensagem):
    while True:
        entrada = input(mensagem).strip()
        entrada = entrada.replace(",", ".")

        try:
            valor = float(entrada)

            if valor <= 0:
                print("Digite um valor maior que zero.")
            else:
                return valor

        except ValueError:
            print("Valor inválido! Exemplo: 1500,50")


# 5. Carregar informações
dados = carregar_dados()


# 6. Apresentação do sistema
print("====================================")
print("             FINANCEFLOW")
print("      Sistema de Controle Financeiro")
print("====================================")


# 7. Menu principal
while True:

    print("\n========== MENU PRINCIPAL ==========")
    print("1 - Cadastrar receita")
    print("2 - Cadastrar despesa")
    print("3 - Consultar saldo")
    print("4 - Sair")
    print("====================================")

    opcao = input("Escolha uma opção: ").strip()

    # CADASTRAR RECEITA
    if opcao == "1":

        valor = ler_valor("Digite o valor da receita: R$ ")

        dados["receitas"] += valor

        salvar_dados(dados)

        print("\nReceita cadastrada com sucesso!")
        print("Total de receitas:", formatar_reais(dados["receitas"]))


    # CADASTRAR DESPESA
    elif opcao == "2":

        valor = ler_valor("Digite o valor da despesa: R$ ")

        dados["despesas"] += valor

        salvar_dados(dados)

        print("\nDespesa cadastrada com sucesso!")
        print("Total de despesas:", formatar_reais(dados["despesas"]))


    # CONSULTAR SALDO
    elif opcao == "3":

        saldo = dados["receitas"] - dados["despesas"]

        print("\n========== RESUMO FINANCEIRO ==========")
        print("Total de receitas:", formatar_reais(dados["receitas"]))
        print("Total de despesas:", formatar_reais(dados["despesas"]))
        print("---------------------------------------")
        print("SALDO ATUAL:", formatar_reais(saldo))
        print("=======================================")


    # SAIR DO SISTEMA
    elif opcao == "4":

        salvar_dados(dados)

        print("\nDados salvos com sucesso!")
        print("Obrigado por utilizar o FinanceFlow!")
        break


    # OPÇÃO INVÁLIDA
    else:
        print("\nOpção inválida! Escolha entre 1 e 4.")
