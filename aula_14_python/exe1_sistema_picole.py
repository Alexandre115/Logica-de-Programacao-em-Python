# Sistema para venda de picolé, com opção de pagamento
# inicializar as variáveis
total = 0.0
sobtotal = 0.0
quanttotal = 0
oppagamento = 0
op = 's'
# Loop para continuar realizando compras no sistema
while op.lower() == 's':
    print("## Sorveteria TabajaraCorp ##")
    print("-- Menu de saboras de picolé --")
    print("1 - Picolé de uva R$ 1,00")
    print("2 - Picolé de laranja R$ 1,25")
    print("3 - Picolé de milho R$ 1,50")
    print("4 - Picolé de coco queimado R$ 1,80")
    print("5 - Picolé de tamarindo R$ 2,00")
    opcao = int(input("Selecione uma das opções: "))

    if opcao <= 0 or opcao > 5:
        print("Você escolheu uma opção inválida!")
        print("Realize a compra novamente!")
    else:
        quantidade = int(input("Quantos picolés você deseja comprar: "))
        quanttotal += quantidade
        print("#"*30)
        if opcao == 1:
            subtotal = quantidade * 1.00
            picole = 'Uva'
        elif opcao == 2:
            subtotal = quantidade * 1.25
            picole = 'Laranja'
        elif opcao == 3:
            subtotal = quantidade * 1.50
            picole = 'Milho'
        elif opcao == 4:
            subtotal = quantidade * 1.80
            picole = 'Coco queimado'
        elif opcao == 5:
            subtotal = quantidade * 2.00
            picole = 'Tamarindo'

        print(f"Você comprou {quantidade} unidade(s) do picolé de {picole}")
        print(f"Você vai pagar R$ {subtotal:.2f}")
        total += subtotal
        print(f"Valor total da sua compra até o momento R$ {total:.2f}")  

    print("#"*30)
    op = input("Deseja continuar comprando? (S/N): ")
# Opções de pagamento
while oppagamento <= 0 or oppagamento > 6:
    print("-"*30)
    print("## Menu de forma de pagamento ##")
    print("1 - A vista em dinheiro ou PIX, 10% de desconto")
    print("2 - No cartão de débito, 5% de desconto")
    print("3 - No cartão de crédito 1X, mesmo valor")
    print("4 - No cartão de crédito 2X, acréscimo de 5%")
    print("5 - No cartão de crédito 3X, acréscimo de 10%")
    print("6 - No cartão de crédito 4x, acréscimo de 15%")
    oppagamento = int(input("Escolha uma opção: "))  
    print("-"*30)     

    if oppagamento <= 0 or oppagamento > 6:
        print("Você escolheu uma opção inválida!") 
    else:
        if oppagamento == 1:
            total -= total * 0.10
            # total = total - total * 0.10
            print("Sua compra recebeu um desconto de 10%")
        elif oppagamento == 2:
            total -= total * 0.05
            print("Sua compra teve um desconto de 5%")
        elif oppagamento == 3:
            print("Sua compra teve o mesmo valor sem acréscimo ou desconto")
        elif oppagamento == 4:
            total += total * 0.05
            parcelamento = total / 2
            print("Sua compra teve um acréscimo de 5%")
            print(f"Parcelado em 2X de R$ {parcelamento:.2f}")
        elif oppagamento == 5:
            total += total * 0.10
            parcelamento = total / 3
            print("Sua compra teve um acréscimo de 10%")
            print(f"Parcelado em 3X de R$ {parcelamento:.2f}")
        elif oppagamento == 6:
            total += total * 0.15
            parcelamento = total / 4
            print("Sua compra teve um acréscimo de 15%")
            print(f"Parcelado em 4X de R$ {parcelamento:.2f}")

        print(f"Quantidade total de picolés comprados: {quanttotal} unidade(s)")
        print(f"Valor total da sua compra R$ {total:.2f}")    
