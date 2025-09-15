'''
Você vai desenvolver um sistema para venda de ingressos do cinema Cine TabaraCorp. 
Ao iniciar, o sistema deve apresentar o nome do cinema e, em seguida, solicitar 
que o cliente informe o nome do filme que deseja assistir, o valor do ingresso 
padrão e a quantidade de ingressos que deseja comprar. Depois disso, o sistema 
deve mostrar as opções de assento disponíveis, sendo elas: assento comum 
(sem acréscimo no valor), assento VIP (com acréscimo de vinte por cento) 
e assento premium (com acréscimo de trinta e cinco por cento). 
O cliente deverá escolher uma das três opções. Caso ele escolha uma opção inválida, 
o sistema deve exibir uma mensagem de erro e encerrar a operação. 
Se a opção for válida, o sistema deve calcular o valor total da compra com base no 
valor unitário do ingresso, na quantidade de ingressos solicitados e no acréscimo 
correspondente ao tipo de assento escolhido. Ao final, devem ser exibidas as seguintes 
informações: o nome do filme, a quantidade de ingressos comprados, o tipo de assento 
escolhido e o valor total da compra formatado com duas casas decimais. 

'''

print("### Cine TabaraCorp ###")
filme = input("Informe o nome do filme: ")
preco_base = float(input("Informe o valor do ingresso padrão R$ "))
quantidade = int(input("Quantos ingressos deseja comprar? "))
# Menu com tipos de assento
print("\n### Escolha o tipo de assento ###")
print("1 - Assento Comum (sem acréscimo)")
print("2 - Assento VIP (+20% no valor)")
print("3 - Assento Premium (+35% no valor)")
tipo = int(input("Escolha uma das opções (1, 2 ou 3): "))
print("##########################################")
# Verificar se a opção é válida
if tipo < 1 or tipo > 3:
    print("Opção inválida! Tente novamente.")
else:
    print(f"\nFilme selecionado: {filme}")
    print(f"Quantidade de ingressos: {quantidade}")
    # Calcular valor final conforme tipo de assento
    if tipo == 1:
        total = preco_base * quantidade
        print("Você escolheu: Assento Comum (sem acréscimo)")
    elif tipo == 2:
        total = (preco_base * 1.20) * quantidade
        print("Você escolheu: Assento VIP (+20%)")
    else:
        total = (preco_base * 1.35) * quantidade
        print("Você escolheu: Assento Premium (+35%)")

    print(f"Valor total da compra: R$ {total:.2f}")