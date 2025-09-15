# Criando um um exemplo de estrutura, utilizando o laço de repetição for

valor = int(input("Informe um número inteiro: "))
# Estrutura de repetição for
for i in range(1, valor + 1):
    '''
    o range(1, valor + 1) é equivalente ao for i de 1 até um valor
    '''
    print(f"Valor da variável i é: {i}")

print("#"*30)   
n1 = int(input("Informe um número inteiro: ")) 
soma = 0
for i in range(1, n1 + 1):
    soma += 1
    print("Valor da variável i: ",i)

print("Quantidade de números impressos: ",soma)    
