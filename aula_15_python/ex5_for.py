'''
CRIE UM SISTEMA DE COMPRAS
O SISTEMA DEVE SOLICITAR QUANTOS CLIENTES DESEJA CADASTRAR.
APÓS, O SISTEMA DEVE SOLICITAR O NOME DO CLIENTE, O PRODUTO ESCOLHIDO, O PREÇO DO PRODUTO E A QUANTIDADE COMPRADA.
APRESENTAR AO FINAL OS DADOS SOLICITADOS, O VALOR TOTAL DA COMPRA E A FORMA DE PAGAMENTO:
PARCELADO EM ATÉ 10X SEM JUROS PARA COMPRAS MAIORES OU IGUAIS A R$ 500
PARCELADO EM ATÉ 5X SEM JUROS PARA COMPRAS MAIORES OU IGUAIS A R$ 200
À VISTA PARA COMPRAS MENORES QUE R$ 200.

UTILIZE O LAÇO FOR
'''
# Cabeçalho do sistema
print("## Sistema de Compras ##")

# Entrada da quantidade de clientes
quant = int(input("Informe a quantidade de clientes que deseja cadastrar: "))

# Laço para processar os dados de cada cliente
for i in range(1, quant + 1):
    print("\n----------------------------")
    nome = input("Informe o nome do cliente: ")
    produto = input("Informe o produto comprado: ")
    preco = float(input("Informe o preço do produto (R$): "))
    quantidade = int(input("Informe a quantidade comprada: "))

    total = preco * quantidade

    print("##########################")
    print("Nome do cliente:", nome)
    print("Produto:", produto)
    print("Preço unitário: R$", preco)
    print("Quantidade:", quantidade)
    print(f"Total da compra: R$ {total:.2f}")

    print("Forma de pagamento:", end=" ")
    if total >= 500:
        print("Parcelado em até 10x sem juros")
    elif total >= 200:
        print("Parcelado em até 5x sem juros")
    else:
        print("À vista apenas")