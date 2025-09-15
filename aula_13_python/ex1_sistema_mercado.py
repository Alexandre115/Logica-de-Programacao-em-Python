'''
CRIE UM SISTEMA PARA UM MERCADINHO
O SISTEMA DEVE APRESENTAR UM MENU DE PRODUTOS
1 - ARROZ - 1KG R$ 3.50
2 - FEIJÃO - 1KG R$ 7,50
3 - LEITE DE SAQUINHO R$ 4,00
4 - CAFÉ - 500GM R$ 28,00
5 - TRAKINAS 125GM R$ 5,00
6 - CHOCOLATE 90GM R$ 6,25
7 - COCA COLA 2LT R$ 8,99

O SISTEMA VALIDAR A OPÇÃO ESCOLHIDA
O SISTEMA DEVE MOSTRAR A CADA COMPRA, A QUANTIDADE DE PRODUTOS COMPRADOS E O SUBTOTAL DA COMPRA E O VALOR FINAL DA COMPRA ATÉ O MOMENTO.
O SISTEMA DEVE PERMITIR, REALIZAR NOVAS COMPRAS
O SISTEMA DEVE TESTAR A OPÇÕES DE REALIZAR UMA NOVA COMPRA OU NÃO
CASO A PESSOA ESCOLHA A OPÇÃO DE NÃO REALIZAR UMA NOVA COMPRA, O SISTEMA DEVE APRESENTAR UM RELATÓRIO FINAL COM:
A QUANTIDADE TOTAL DE PRODUTOS COMPRADOS
E O TOTAL DE TODAS AS COMPRAS 
'''
# Inicializa variáveis
total = 0.0
quanttotal = 0
op = "s"

# Loop para continuar realizando compras enquanto o usuário desejar
while op.lower() == "s":
    while True:
        try:
            print("## Mercadinho TabajaraCorp ##")
            print("### Menu de produtos ###")
            print("1 - ARROZ - 1KG R$ 3,50")
            print("2 - FEIJÃO - 1KG R$ 7,50")
            print("3 - LEITE DE SAQUINHO R$ 4,00")
            print("4 - CAFÉ - 500GM R$ 28,00")
            print("5 - TRAKINAS 125GM R$ 5,00")
            print("6 - CHOCOLATE 90GM R$ 6,25")
            print("7 - COCA COLA 2LT R$ 8,99")
            opcao = int(input("Selecione uma das opções: "))            
            if 1 <= opcao <= 7:
                break
            else:
                print("Você digitou uma opção errada! Digite um número entre 1 e 7.")
                print("#"*20)
        except ValueError:
            print("Entrada inválida! Digite um número entre 1 e 7.") 
            print("#"*20)    
    # Solicita a quantidade de picolés
    quantidade = int(input("Quantos produtos você deseja comprar? "))
    quanttotal += quantidade
    #quanttotal = quanttotal + quantidade
    print("#####################################")        
    # Calcula o subtotal e o nome do picolé com base na escolha do cliente
    if opcao == 1:
        subtotal = quantidade * 3.50
        produto = "Arroz 1kg"
    elif opcao == 2:
        subtotal = quantidade * 7.50
        produto = "Feijão 1kg"
    elif opcao == 3:
        subtotal = quantidade * 4.00
        produto = "Leite de saquinho 1lt"
    elif opcao == 4:
        subtotal = quantidade * 28.00
        produto = "Café 500gm"
    elif opcao == 5:
        subtotal = quantidade * 5.00
        produto = "Traquinas 125gm"
    elif opcao == 6:
        subtotal = quantidade * 6.25
        produto = "chocolate 90gm"
    else:
        subtotal = quantidade * 8.99
        produto = "Coca Cola 2lt"
        
    # Exibe a compra do cliente
    print(f"Você comprou {quantidade} unidade(s) do produto: {produto}")
    print(f"Você vai pagar R$ {subtotal:.2f}")
        
    # Atualiza o total
    total += subtotal
    print(f"Valor total da sua compra até o momento: R$ {total:.2f}")
    
    print("################################")
    
    # Pergunta se o cliente deseja continuar comprando
    #op = input("Deseja continuar comprando? (S/N): ")
    while True:
        op = input("Deseja continuar comprando? (S/N): ").lower()
        if op == 's':
            break  # volta para o while op.lower() == "s"
        elif op == 'n':
            print("Fim do programa!")
            break  # encerra imediatamente
        else:
            print("Você digitou uma informação errada! Digite S para sim ou N para não.")

    # Exibe o total de picolés comprados e o valor total da compra
print("#############################################")
print(f"Quantidade total de produtos comprados: {quanttotal} unidades.")
print(f"Valor total da sua compra: R$ {total:.2f}")
print("## AS ORGANIZAÇÕES TABAJARACORP AGRADECEM SUA PREFERÊNCIA!")
print("VOLTE SEMPRE!")