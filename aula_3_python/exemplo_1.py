# Sistema escolar para calcular as notas e a média

# Seção de coleta de dados
nome = input("Informe o nome do aluno: ")
turma = input("Informe a turma: ")
n1 = int(input("Informe a primeira nota: "))
n2 = int(input("Informe a segunda nota: "))
n3 = int(input("Informe a terceira nota: "))
n4 = int(input("Informe a quarta nota: "))
n5 = int(input("Informe a quinta nota: "))

# Calculando as notas e a média escolar
media = (n1 + n2 + n3 + n4 + n5) / 5
# soma = n1 + n2 + n3 + n4 + n5
# media = soma / 5

# Exibindo o resultado na tela
print("####################################")
print(f"Nome do aluno: {nome}")
print("Turma: ",turma)
print(f"Notas: 1°: {n1}, 2°: {n2}, 3°: {n3}, 4°: {n4}, 5°: {n5}")
print("Notas: 1°:",n1," 2°:",n2," 3°:",n3," 4°:",n4," 5°:",n5)
print(f"Média final : {media:.1f}")