quantidade = int(input("Informe quantos registros deseja realizar: "))
for i in range(1, quantidade + 1):
    print(f"\nPessoa: {i}")
    nome = input("Digite o nome: ")
    sobrenome = input("Digite o sobrenome: ")
    signo = input("Digite o signo da pessoa: ")
    telefone  = int(input("Digite o telefoe da pessoa: "))

    print("-"*30)
    print(f"Nome completo da pessoa: {nome} {sobrenome}")
    print(f"Signo da pessoa: {signo}")
    print(f"Telefone da pessoa: {telefone}")
