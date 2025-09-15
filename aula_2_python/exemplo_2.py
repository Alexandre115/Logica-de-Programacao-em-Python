# Exemplo de cadastro completo
print("## Formulário de cadastro TabajaraCorp ##")
# Declaração das variáveis
# Lembrando que não é obrigatório
nome = ""
sobrenome = ""
idade = 0
sexo = ""
endereco = ""
bairro = ""
cidade = ""
estado = ""
telefone = ""
cpf = ""
rg = ""
email = ""
# Entrada de dados pelo usuário
nome = input("Digite o seu nome: ")
sobrenome = input("Digite o seu sobrenome: ")
idade = int(input("Digite a sua idade: "))
sexo = input("Digite o seu sexo: ")
endereco = input("Digite o seu endereço: ")
bairro = input("Digite o seu bairro: ")
cidade = input("Digite a sua cidade: ")
estado = input("Digite o seu estado: ")
telefone = input("Digite o seu telefone: ")
cpf = input("Digite o seu CPF: ")
rg = input("Digite o seu RG: ")
email = input("Digite o seu e-mail: ")

# Saída dos dados
print("#############################")
print(f"Nome completo do usuário: {nome} {sobrenome}")
print(f"Endereço completo: rua: {endereco}, bairro: {bairro}, cidade: {cidade}, estado: {estado}")
print("Telefone: ",telefone)
print("CPF: ",cpf)
print("RG: ",rg)
print("E-mail: ",email)