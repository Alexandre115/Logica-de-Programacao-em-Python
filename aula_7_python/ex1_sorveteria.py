'''
CRIE UM SISTEMA PARA UMA SORVETERIA
O SISTEMA DEVE APRESENTAR UM MENU DE OPÇÕES DE SABORES
1 - PICOLÉ DE UVA R$ 1,00
2 - PICOLÉ DE LARANJA R$ 1,25
3 - PICOLÉ DE MILHO R$ 1,50
4 - PICOLÉ DE COCO QUEIMADO R$ 1,80
5 - PICOLÉ DE TAMARINDO R$ 2,00
O CLIENTE PODE ESCOLHER A QUANTIDADE DE PICOLÉS QUE DESEJA COMPRAR.
AO FINAL, MOSTRE A QUANTIDADE DE PICOLÉS COMPRADOS, O SABOR E O VALOR TOTAL DA COMPRA.
O SISTEMA DEVE MOSTRAR UMA MENSAGEM, CASO O CLIENTE ESCOLHA UMA OPÇÃO ERRADA.
'''
print("## Sorveteria TabajaraCorp ##")
print("-- Menu de sabores --")
print("1 - Picolé de Uva R$ 1,00")
print("2 - Picolé de Laranja R$ 1,25")
print("3 - Picole de Milho R$ 1,50")
print("4 - Picolé de Coco queimado R$ 1,80")
print("5 - Picolé de Tamarindo R$ 2,00")
opcao = int(input("Selecione uma das opções (1, 2, 3, 4 ou 5):"))

# Verificar se a opção escolhida é válida
if opcao <= 0 or opcao >= 6:
    print("Você escolheu uma opção inválida!")
    print("Realize a compra novamente!")
else:
    quantidade = int(input("Informe quantos picolés deseja comprar: "))
    print("###################################")
    if opcao == 1:
        total = quantidade * 1.00
        picole = "Uva"
    elif opcao == 2:
        total = quantidade * 1.25
        picole = "Laranja"
    elif opcao == 3:
        total = quantidade * 1.50
        picole = "Milho"
    elif opcao == 4:
        total = quantidade * 1.80
        picole = "Coco queimado"
    else:
        total = quantidade * 2.00
        picole = "Tamarindo"

    # Exibe o resumo da compra
    print(f"Você comprou {quantidade} unidade(s) de picolé de {picole}")
    print(f"Valor total da sua compra R$ {total:.2f}")