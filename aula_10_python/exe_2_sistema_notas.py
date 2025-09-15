# Programa para calcular a média final de um aluno e sua situação acadêmica
# Solicita as três notas do aluno
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))
# Calcula a média das notas
media = (n1 + n2 + n3) / 3
# Exibe as informações do aluno
print("#"*20)
print(f"Primeira nota: {n1}")
print(f"Segunda nota: {n2}")
print(f"Terceira nota: {n3}")
print(f"A média final do aluno foi: {media:.1f}")
# Determina a situação do aluno com base na média usando match-case (equivalente ao switch)
match media:
    case _ if 0 <= media < 5:
        print("O aluno está Reprovado.")
    case _ if 5 <= media < 7:
        print("O aluno está em Recuperação.")
    case _ if 7 <= media <= 10:
        print("O aluno está Aprovado.")
    case _:
        print("Média inválida.")