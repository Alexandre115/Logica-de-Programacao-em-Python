# Sistema de notas
print("## Sistema de notas ##")

# Solicita o nome do aluno
nome = input("Informe o nome do aluno: ")

# Solicita a turma do aluno
turma = input("Informe a turma: ")

# Solicita as cinco notas do aluno
n1 = int(input("Informe a primeira nota: "))
n2 = int(input("Informe a segunda nota: "))
n3 = int(input("Informe a terceira nota: "))
n4 = int(input("Informe a quarta nota: "))
n5 = int(input("Informe a quinta nota: "))

# Cálculo da média final
media = (n1 + n2 + n3 + n4 + n5) / 5

# Exibe as informações do aluno
print("######################################")
print("## Informações do aluno ##")
print(f"Nome do aluno: {nome}")
print(f"Turma: {turma}")
print(f"Primeira nota: {n1}")
print(f"Segunda nota: {n2}")
print(f"Terceira nota: {n3}")
print(f"Quarta nota: {n4}")
print(f"Quinta nota: {n5}")
print(f"Média final: {media:.1f}")  # Exibe a média com uma casa decimal

# Verifica a situação curricular do aluno
print("Situação curricular do aluno: ",end="")
if 7 <= media <= 10:
    print("Aprovado!")
elif 5 <= media < 7:
    print("Recuperação!")
elif 0 <= media < 5:
    print("Reprovado!")
else:
    print("Falha no sistema. A média final está incorreta!")

'''
if media >= 7:
    print("Aprovado!")
elif media >= 5:
    print("Recuperação!")
else:
    print("Reprovado!")
'''    
