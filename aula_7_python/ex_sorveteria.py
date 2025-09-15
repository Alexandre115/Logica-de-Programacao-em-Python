# Sorveteria
# Descrição: Sistema para realizar compras de picolés

# Sistema para venda de picolés
print("## Sorveteria do Sor Miguel ##")
print("### Menu de sabores de Picolés ###")
print("1- Picolé de uva R$ 1,00")
print("2- Picolé de laranja R$ 1,25")
print("3- Picolé de milho R$ 1,50")
print("4- Picolé de coco queimado R$ 1,80")
print("5- Picolé de tamarindo R$ 2,00")

# Solicita a opção do usuário
opcao = int(input("Selecione uma das opções: "))

# Verifica se a opção escolhida é válida
if opcao <= 0 or opcao > 5:
    print("Você escolheu uma opção inválida!")
    print("Realize a compra novamente!")
else:
    # Solicita a quantidade de picolés
    quantidade = int(input("Quantos picolés você deseja comprar: "))
    print("#####################################")

    # Calcula o total dependendo da opção escolhida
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
    elif opcao == 5:
        total = quantidade * 2.00
        picole = "Tamarindo"

    # Exibe o resumo da compra
    print(f"Você comprou {quantidade} unidade(s) do picolé de {picole}")
    print(f"Valor total da sua compra: R$ {total:.2f}")
