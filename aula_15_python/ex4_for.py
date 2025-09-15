# Cabeçalho do sistema
print("## Sistema de notas ##")

# Entrada da quantidade de registros
quant = int(input("Informe a quantidade de registros que deseja realizar: "))

# Laço para processar os dados de cada aluno
for i in range(1, quant + 1):
    print("\n----------------------------")
    nome = input("Informe o nome do aluno: ")
    turma = input("Informe a turma: ")
    n1 = int(input("Informe a primeira nota: "))
    n2 = int(input("Informe a segunda nota: "))
    n3 = int(input("Informe a terceira nota: "))
    
    media = (n1 + n2 + n3) / 3

    print("##########################")
    print("Nome do aluno:", nome)
    print("Turma:", turma)
    print("Primeira nota:", n1)
    print("Segunda nota:", n2)
    print("Terceira nota:", n3)
    print(f"Média final: {media:.1f}")
    
    print("Situação curricular do aluno:", end=" ")
    if media >= 7:
        print("Aprovado!")
    elif media >= 5:
        print("Recuperação!")
    else:
        print("Reprovado!")