# Trabalhando com a função while(laço de repetição)
# Inicializar a váriável da função
op = "s"
# Loop enquanto o usuário desejar continuar
while op.lower() == "s":
    # Solicitar um número ao usuário
    num = int(input("Informe um número: "))
    # Exibir o número digitado
    print("-"*20)
    print(f"O número digitado foi: {num}")
    print("-"*20)

    # Perguntar se o usuário deseja continuar
    op = input("Deseja continuar? (s/n): ").lower()
