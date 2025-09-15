# Sistema de condição de pagamento
print("## Sistema de condição de pagamento TabajraCorp ##")
nome = input("Digite o nome do cliente: ")
venda = float(input("Digite o valor da compar R$ "))

# Exibir menu de forma de pagamento
print("## Menu de opções de forma de pagamento ##")
print("1 - Venda a vista - desconto de 10%")
print("2 - Venda a prazo 30 dias - desconto de 5%")
print("3 - Venda a prazo 60 dias - mesmo valor")
print("4 - Venda a prazo 90 dias - acréscimo de 5%")
print("5 - Venda com cartão de débito - desconto de 8%")
print("6 - Venda com cartão de crédito - desconto de 7%")

#print("#"*30)
# Utilizando o while para testar a condição verdadeira ou falsa
tentativa = True
while tentativa:
    try:
        op = int(input("Escolha uma das opções: "))
        #if op >= 1 and op <= 6
        if 1 <= op <= 6:
            tentativa = False
        else:
            print("Opção inválida! Tente novamente.")
    except ValueError:
        print("Entrada inválida! Tente novamente.")

match op:
    case 1:
        pagamento = venda -(venda * 0.10)
    case 2:
        pagamento = venda -(venda * 0.05)
    case 3:
        pagamento = venda
    case 4:
        pagamento = venda +(venda * 0.05)
    case 5:
        pagamento = venda -(venda * 0.08)
    case 6:
        pagamento = venda -(venda * 0.07)

print(f"Nome do cliente: {nome}")
print(f"Total da venda R$ {pagamento:.2f}")        
        
        
        
