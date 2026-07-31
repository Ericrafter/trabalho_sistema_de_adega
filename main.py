from arvore_b import ArvoreB
from pessoa import Pessoa

import sqlite3
from datetime import datetime as dt

# -----------------------------------------------------------

conexao = sqlite3.connect("dados_bancarios.db")
cursor = conexao.cursor()

# Banco de dados
cursor.execute("""CREATE TABLE IF NOT EXISTS Lucro_Diario (
               id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               numero_de_vendas INTEGER NOT NULL,
               operacoes_realizadas INTEGER NOT NULL,
               lucro_do_dia REAL NOT NULL
               )""")
conexao.commit()

cursor.execute("""CREATE TABLE IF NOT EXISTS Registros (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               horario TEXT NOT NULL,
               valor_venda REAL NOT NULL,
               quantidade INTEGER NOT NULL)""")
conexao.commit()

# -----------------------------------------------------------

produtos = []

arvore_fornecedores = ArvoreB()

lucro_diario = 0
total_de_operacoes = 0
total_de_unidades_vendidas = 0

# -----------------------------------------------------------

# CADASTRO DE PRODUTOS

def cadastrar_produto():
    print("\n")
    codigo = input("Informe o código do produto: ")
    nome = input("Informe o nome do produto: ")
    valor_compra = float(input("Informe o valor de compra: "))
    valor_venda = float(input("Informe o valor de venda: "))
    quantidade = int(input("Informe a quantidade: "))

    produto = {
        "nome": nome,
        "codigo": codigo,
        "quantidade": quantidade,
        "valor_compra": valor_compra,
        "valor_venda": valor_venda
    }

    produtos.append(produto)

    print(f"Produto {nome} cadastrado com sucesso!")

# -----------------------------------------------------------

# BUSCAR PRODUTOS

def buscar_produto():
    print("\n")
    print("--- Buscar Produto pelo Código ---")
    codigo = input("Código: ")
    encontrado = False

    for produto in produtos:
        if produto["codigo"] == codigo:
            print("Produto encontrado!")
            print(f"- Nome: {produto['nome']}")
            print(f"- Código: {produto['codigo']}")
            print(f"- Quantidade: {produto['quantidade']}")
            print(f"- Valor de compra: {produto['valor_compra']}R$")
            print(f"- Valor de venda: {produto['valor_venda']}R$")
            encontrado = True
            break

    if not encontrado:
        print("Produto não encontrado!")

# -----------------------------------------------------------

# VERIFICAR ESTOQUE DE PRODUTOS

def ver_estoque():
    print("\n")
    if not produtos:
        print("Nenhum produto cadastrado!")
    else:
        print("--- Produtos disponíveis ---")
        for produto in produtos:
            print(f"- Nome: {produto['nome']}")
            print(f"  Código: {produto['codigo']}")
            print(f"  Quantidade: {produto['quantidade']}")
            print(f"  Valor de compra: {produto['valor_compra']}R$")
            print(f"  Valor de venda: {produto['valor_venda']}R$")
            print("---------------------------")

# -----------------------------------------------------------

# REALIZAR VENDA DE PRODUTOS

def realizar_venda():
    print("\n")
    global lucro_diario
    global total_de_operacoes
    global total_de_unidades_vendidas

    if not produtos:
        print("Nenhum produto cadastrado!")
        return

    codigo = input("Informe o código do produto a vender: ")
    encontrado = False

    for produto in produtos:
        if produto["codigo"] == codigo:
            encontrado = True
            compra_unidades = int(input("Quantidade a vender: "))

            if compra_unidades <= produto["quantidade"]:
                produto["quantidade"] -= compra_unidades

                lucro_unitario = produto["valor_venda"] - produto["valor_compra"]
                lucro_venda = lucro_unitario * compra_unidades

                lucro_diario += lucro_venda
                total_de_operacoes += 1
                total_de_unidades_vendidas += compra_unidades

                agora = dt.now().strftime("%d/%m/%Y %H:%M:%S")

                cursor.execute("""
                INSERT INTO Registros (horario, valor_venda, quantidade)
                VALUES (?, ?, ?)
                """, (agora, lucro_venda, compra_unidades))
                conexao.commit()    

                print("Venda realizada com sucesso!")
                print(f"Novo estoque: {produto['quantidade']}")
            else:
                print("Estoque insuficiente!")
            break

    if not encontrado:
        print("Produto não encontrado!")

# -----------------------------------------------------------

# CADASTRAR FORNECEDOR DE PRODUTOS

def cadastrar_fornecedor():

    print("\n=== Cadastro de Pessoa Fornecedora ===")

    cpf = input("CPF do responsável: ")

    if not cpf.isdigit():
        print("CPF inválido.")
        return

    cpf = int(cpf)

    nome = input("Nome do responsável: ")
    empresa = input("Empresa: ")
    cargo = input("Cargo na empresa: ")
    telefone = input("Telefone: ")
    cidade = input("Cidade: ")

    fornecedor = Pessoa(
        cpf,
        nome,
        empresa,
        cargo,
        telefone,
        cidade
    )

    arvore_fornecedores.inserir(fornecedor)

    print("\nPessoa fornecedora cadastrada com sucesso!")

# -----------------------------------------------------------

# BUSCAR FORNECEDOR REGISTRADO

def buscar_fornecedor():

    print("\n=== Buscar Pessoa Fornecedora ===")

    cpf = input("CPF: ")

    if not cpf.isdigit():
        print("CPF inválido.")
        return

    cpf = int(cpf)

    pessoa = arvore_fornecedores.buscar(cpf)

    if pessoa is None:
        print("\nPessoa não encontrada.")
    else:
        print("\nPessoa encontrada:")
        print(pessoa)

# -----------------------------------------------------------

# VERIFICAR FORNECEDORES REGISTRADOS

def mostrar_fornecedores():

    print("\n=== Árvore B ===")

    if len(arvore_fornecedores.raiz.chaves) == 0:
        print("Nenhuma pessoa cadastrada.")
        return

    arvore_fornecedores.imprimir()

# -----------------------------------------------------------

# VERIFICAR REGISTROS DE VENDA

def mostrar_registros():
    print("\n--- REGISTROS ---")

    cursor.execute("SELECT * FROM Registros")
    registros = cursor.fetchall()

    if not registros:
        print("Nenhum registro encontrado!")
        return

    for registro in registros:
        print(f"ID: {registro[0]}")
        print(f"Horário: {registro[1]}")
        print(f"Valor: {registro[2]}R$")
        print(f"Quantidade: {registro[3]}")
        print("----------------------")

# -----------------------------------------------------------

# CALCULAR GANHOS DO DIA

def ganhos():
  print("\n")
  print("--- Ganhos Diários ---")
  print(f"Lucro diário: {lucro_diario}R$")
  print(f"Total de vendas: {total_de_operacoes}")
  print(f"Total de unidades vendidas: {total_de_unidades_vendidas}")
  if total_de_operacoes > 0:
    print(f"Lucro médio por venda: {lucro_diario / total_de_operacoes}R$")

# -----------------------------------------------------------

# FINALIZAR OPERAÇÕES DO DIA

def fechar_dia():
    global lucro_diario
    global total_de_operacoes
    global total_de_unidades_vendidas

    print("\n--- Fechamento do Dia ---")
    print(f"Lucro do dia: {lucro_diario}R$")
    print(f"Total de vendas: {total_de_operacoes}")
    print(f"Total de unidades vendidas: {total_de_unidades_vendidas}")

    # Guardando dados no banco de dados (lucro e operações)
    cursor.execute("""INSERT INTO Lucro_Diario
               (numero_de_vendas, operacoes_realizadas, lucro_do_dia)
               VALUES (?, ?, ?)""", (total_de_unidades_vendidas, total_de_operacoes, lucro_diario))
    conexao.commit()

    # Zerando Contadores (resetando caixa)
    lucro_diario = 0
    total_de_operacoes = 0
    total_de_unidades_vendidas = 0

    print("Dia encerrado. Valores zerados e dados registrados.")

# -----------------------------------------------------------

def main():

    while True:

        print("\n=========== ADEGA ===========")

        print("\n--- ESTOQUE ---")
        print("1. Cadastrar produto")
        print("2. Buscar produto")
        print("3. Ver estoque")
        print("4. Realizar venda")

        print("\n--- FORNECEDORES (Árvore B) ---")
        print("5. Cadastrar pessoa fornecedora")
        print("6. Buscar pessoa fornecedora")
        print("7. Mostrar Árvore B")

        print("\n--- RELATÓRIOS ---")
        print("8. Calcular ganhos")
        print("9. Fechar dia")
        print("10. Mostrar registros")

        print("0. Sair")

        try:
            op = int(input("\nOpção >>> "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if op == 1:
            cadastrar_produto()
        elif op == 2:
            buscar_produto()
        elif op == 3:
            ver_estoque()
        elif op == 4:
            realizar_venda()
        elif op == 5:
            cadastrar_fornecedor()
        elif op == 6:
            buscar_fornecedor()
        elif op == 7:
            mostrar_fornecedores()
        elif op == 8:
            ganhos()
        elif op == 9:
            fechar_dia()
        elif op == 10:
            mostrar_registros()
        elif op == 0:
            print("\nEncerrando programa...")
            conexao.close()
            break

        else:
            print("\nOpção inválida!")
main()