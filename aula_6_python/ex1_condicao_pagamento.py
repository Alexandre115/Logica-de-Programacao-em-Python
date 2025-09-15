'''
Vamos criar um sistema para compra de um produto, a quantidade 
e escolher a forma de pagamento
'''
print("## Lojas TabajaraCorp ##")
nome = input("Informe o nome do produto: ")
etiqueta = float(input("Informe o valor do produto na etiqueta R$ "))
quantidade = int(input("Informe a quantidade de produtos que deseja comprar: "))

# Criar um menu de opções de forma de pagamento
print("## Menu de opções de pagamento ##")
print("1 - A vista em dinheiro, PIX ou cheque, 15% desconto.")
print("2 - A vista no cartão de débito, 10% desconto.")
print("3 - Parcelado em 2X, preço normal sem juros ou acréscimo.")
print("4 - Parcelado em 3X, com acréscimo de 10%")
opcao = int(input("Escolha uma das opções(1,2,3 ou 4): "))
print("############################################")

# Testar se a opção escolhida é entre 1 e 4
if opcao <= 0 or opcao >= 5:
    print("Você digitou uma opções invalida!")
    print("Realize a compra novamente!")
else:
    # Exibir algumas informações
    print(f"Nome do produto comprado: {nome}")
    print(f"Valor do produto na etiqueta R$ {etiqueta:.2f}")
    print(f"Quantidade de produtos comprados: {quantidade}")

    # Realizar o calculo, pela escolha da opção de pagamento
    if opcao == 1:
        total = (etiqueta - (etiqueta * 0.15))* quantidade
        print("Você vai receber 15% de desconto.")
    elif opcao == 2:
        total = (etiqueta -(etiqueta * 0.10))* quantidade
        print("Você vai receber 10% de desconto.")
    elif opcao == 3:
        total = etiqueta * quantidade
        parcelado = total / 2
        print("Você não vai receber nenhum desconto, e não vai ter acréscimo.")
        print(f"Compra parcelada em 2X de R$ {parcelado:.2f}")
    else:
        total = (etiqueta +(etiqueta * 0.10))* quantidade
        parcelado = total / 3
        print("Sua compra vai ter um acréscimo da 10%")
        print(f"Compra parcelada em 3X de RS {parcelado:.2f}")

    # Exibir o valor total da compra
    print(f"Valor total da compra R$ {total:.2f}")    