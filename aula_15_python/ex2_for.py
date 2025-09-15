'''
Sistema para cadastrar 5 dados de um usuário, e verificar qual é mais velho
'''
maior = 0
nomemaior = ""
# Estrutura de repetição para ler os dados de 5 pessoas
for i in range(1, 6):
    nome = input("Digite o nome do usuário: ")
    idade = int(input("Digite a idade do usuário: "))
    print("#"*20)
    print("Nome da pessoa: ",nome)
    print("Idade da pessoa: ",idade)
    print("-"*20)

    if idade > maior:
        nomemaior = nome
        maior = idade

# Exibe o resultado final
print("*"*20)
print("Nome da pessoa mais velha: ",nomemaior)
print("Idade da pessoa mais velha: ",maior)        
