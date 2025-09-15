# Revisão de impressão na tela
# Criação de variável

# Declaração das variáveis
nome = ""
nome_dono = ""
raca = ""
idade = 0

print("## Petshop TabajaraCorp ##")
# Entrada de dados
nome = input("Digite o nome do cusco: ")
nome_dono = input("Digite o nome do dono: ")
raca = input("Digite a raça do cusco: ")
idade = int(input("Digite a idade do cusco: "))

print("#################################")
# Saída dos dados solicitados
print(f"Nome do Cusco: {nome}")
print(f"Nome do dono do cusco: {nome_dono}")
print(f"Raça do cusco: {raca}")
print(f"Idade do cusco: {idade}")
print("#################################")
print("Outra forma de mostrar os dados")
print(f"Nome do cusco: {nome}, Raça: {raca}, idade: {idade}, dono: {nome_dono}")
print("###################################")
print("Outra forma de imprimir os dados")
print("Nome do cusco: ",nome)
print("Nome do dono do cusco: ",nome_dono)
print("Raça do cusco: ",raca)
print("Idade do cusco: ",idade)
print("###################")
print("Nome do cusco: ",nome,", Raça: ",raca,", idade: ",idade)
print("Nome do dono: ",nome_dono)