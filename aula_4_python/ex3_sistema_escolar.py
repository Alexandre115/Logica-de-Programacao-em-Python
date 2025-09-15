'''
Sistema escolar
CRIE UM SISTEMA ESCOLAR.
o SISTEMA DEVE SOLICITAR O NOME DO ALUNO, A TURMA E SUAS 4 NOTAS.
MOSTRAR AO FINAL OS DADOS SOLICITADOS, A MÉDIA FINAL E A SITUAÇÃO CURRICULAR
SE A MÉDIA FINAL FOR MAIOR OU IGUAL A 7, MOSTRAR UMA MENSAGEM DIZENDO "APROVADO", CASO A MÉDIA FOR MENOR QUE 7, MOSTRAR UMA MENSAGEM DE "REPROVADO"
'''
print("## Sistema escolar TabajaraCorp ##")
nome = input("Digite o nome do aluno: ")
turma = input("Digite o turma do aluno: ")
n1 = int(input("Digite a primeira nota: "))
n2 = int(input("Digite a segunda nota: "))
n3 = int(input("Digite a terceira nota: "))
n4 = int(input("Digite a quarta nota: "))

media = (n1+n2+n3+n4) / 4
print("####################################")
print("## Dados do aluno ##")
print(f"nome do aluno: {nome}")
print(f"Turma: {turma}")
print(f"Primeira nota: {n1}")
print(f"Segunda nota: {n2}")
print(f"Terceira nota: {n3}")
print(f"Quarta nota: {n4}")
print(f"Média final do aluno: {media:.1f}")
print("Situação curricular: ", end="")

if media >= 7:
    print("Aprovado!")
else:
    print("Reprovado!")