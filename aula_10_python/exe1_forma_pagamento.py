# Criar um sistema de forma de pagamento
print("## Lojas TabajaraCorp ##")
nome = input("Informe o nome do cliente: ")
venda = float(input("Digite o valor da compra R$ "))
# Criar uma menu de forma de pagamento
print("## Menu de opções de pagamento ##")
print("1 - Venda a vista - desconto de 10%")
print("2 - Venda a prazo 30 dias - desconto de 5%")
print("3 - venda a prazo 60 dias - mesmo preço")
print("4 - venda a prazo 90 dias - acréscimo de 5%")
print("5 - Venda no cartão de débito - desconto de 8%")
print("6 - Vanda no cartão de crédito - desconto de 7%")
op = int(input("Escolha uma das opções acima (1,2,3,4,5 ou 6): "))
print("#################################################")

if op <= 0 or op > 6:
    print("Você escolheu uma opção errada!")
else:
    match op:
        case 1:
            pagamento = venda - (venda  * 0.10)
        case 2:
            pagamento = venda - (venda * 0.05)
        case 3:
            pagamento = venda
        case 4:
            pagamento = venda + (venda * 0.05)
        case 5:
            pagamento = venda - (venda * 0.08)
        case 6:
            pagamento = venda - (venda * 0.07)

    # Exibir os resultados
    print(f"Nome do cliente: {nome}")
    print(f"Total da venda R$ {pagamento:.2f}")        
            
