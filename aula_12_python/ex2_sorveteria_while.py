'''
DESAFIO 2
CRIAR UM SISTEMA PARA UMA SORVETERIA
O SISTEMA DEVE APRESENTAR UM MENU DE OPÇÕES DE SABORAS:
1- Picolé de uva R$ 1,00
2- Picolé de laranja R$ 1,25
3- Picolé de milho R$ 1,50
4- Picolé de coco queimado R$ 1,80
5- Picolé de tamarindo R$ 2,00

CASO A PESSOA ESCOLHA UMA OPÇÃO ERRADA, O SISTEMA DEVE APRESENTAR NOVAMENTE O MENU
CASO A SEJA ESCOLHIDO UMA OPÇÃO CORRETA, O SISTEMA DEVE PERGUNTAR A QUANTIDADE DE PICOLÉS QUE DESEJA COMPRAR
APÓS DEVE APRESENTAR A QUANTIDADE DE PICOLES COMPRADOS E O SUBTOTAL DA COMPRA.
DEPOIS PERGUNTAR SE A PESSOA DESEJA CONTINUAR COMPRANDO, CASO A RESPOSTA SEJA SIM, APRESENTAR O MENU NOVAMENTE.
CASO A RESPOSTA SEJA NÃO, MOSTRAR A QUANTIDADE TOTAL DE PICOLÉS COMPRADOS E O VALOR TOTAL DA COMPRA.
'''

# Inicializa variáveis
total = 0.0
quanttotal = 0
op = "S"

# Loop para continuar realizando compras enquanto o usuário desejar
while op.lower() == "s":
    while True:
        try:
            print("## Sorveteria do Sor Miguel ##")
            print("### Menu de sabores de Picolés ###")
            print("1- Picolé de uva R$ 1,00")
            print("2- Picolé de laranja R$ 1,25")
            print("3- Picolé de milho R$ 1,50")
            print("4- Picolé de coco queimado R$ 1,80")
            print("5- Picolé de tamarindo R$ 2,00")
            opcao = int(input("Selecione uma das opções: "))
            
            if 1 <= opcao <= 5:
                break
            else:
                print("Você digitou uma opção errada! Digite um número entre 1 e 5.")
        except ValueError:
            print("Entrada inválida! Digite um número entre 1 e 5.")
  
    
    # Solicita a quantidade de picolés
    quantidade = int(input("Quantos picolés você deseja comprar? "))
    quanttotal += quantidade
    print("#####################################")
        
    # Calcula o subtotal e o nome do picolé com base na escolha do cliente
    if opcao == 1:
        subtotal = quantidade * 1.00
        picole = "Uva"
    elif opcao == 2:
        subtotal = quantidade * 1.25
        picole = "Laranja"
    elif opcao == 3:
        subtotal = quantidade * 1.50
        picole = "Milho"
    elif opcao == 4:
        subtotal = quantidade * 1.80
        picole = "Coco queimado"
    elif opcao == 5:
        subtotal = quantidade * 2.00
        picole = "Tamarindo"
        
    # Exibe a compra do cliente
    print(f"Você comprou {quantidade} unidade(s) do picolé de {picole}")
    print(f"Você vai pagar R$ {subtotal:.2f}")
        
    # Atualiza o total
    total += subtotal
    print(f"Valor total da sua compra até o momento: R$ {total:.2f}")
    
    print("################################")
    
    # Pergunta se o cliente deseja continuar comprando
    #op = input("Deseja continuar comprando? (S/N): ")
    while True:
        op = input("Deseja continuar cadastrando? (S/N): ").lower()
        if op == 's':
            break  # volta para o while op.lower() == "s"
        elif op == 'n':
            print("Fim do programa!")
            exit()  # encerra imediatamente
        else:
            print("Você digitou uma informação errada! Digite S para sim ou N para não.")

    # Exibe o total de picolés comprados e o valor total da compra
print("#############################################")
print(f"Quantidade total de picolés comprados: {quanttotal} unidades.")
print(f"Valor total da sua compra: R$ {total:.2f}")