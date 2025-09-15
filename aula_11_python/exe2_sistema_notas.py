# Programa que gerencia notas de alunos e determina sua situação acadêmica

# Loop enquanto o usuário desejar continuar
op = "s"
while op.lower() == "s":
    print("## Sistema de Notas ##")
    
    # Coleta informações do aluno
    nome = input("Informe o nome do aluno: ")
    turma = input("Informe a turma: ")
    
    # Coleta as cinco notas do aluno
    '''tentativa = True
    while tentativa:
        try:
            n1 = float(input("Informe a primeira nota: "))
            n2 = float(input("Informe a segunda nota: "))
            n3 = float(input("Informe a terceira nota: "))
            n4 = float(input("Informe a quarta nota: "))
            n5 = float(input("Informe a quinta nota: "))
            if 0 <= n1 <= 10 and 0 <= n2 <= 10 and 0 <= n3 <= 10 and 0 <= n4 <= 10 and 0 <= n5 <= 10:
                tentativa = False
            else:
                print("Você digitou uma nota errada! Elas devem ser entre 0 e 10")
        except ValueError:
            print("Entrada inválida! Registre novamente as notas entre 0 e 10")
    
    '''
    while True:
        try:
            n1 = float(input("Informe a primeira nota: "))
            n2 = float(input("Informe a segunda nota: "))
            n3 = float(input("Informe a terceira nota: "))
            n4 = float(input("Informe a quarta nota: "))
            n5 = float(input("Informe a quinta nota: "))
            
            if (0 <= n1 <= 10 and
                0 <= n2 <= 10 and
                0 <= n3 <= 10 and
                0 <= n4 <= 10 and
                0 <= n5 <= 10):
                break
            else:
                print("Você digitou uma nota errada! Elas devem ser entre 0 e 10.")
        except ValueError:
            print("Entrada inválida! Registre novamente as notas entre 0 e 10.")
    
    # Calcula a média das notas
    media = (n1 + n2 + n3 + n4 + n5) / 5
    
    # Exibe as informações do aluno
    print("## Informações do aluno ##")
    print(f"Nome do aluno: {nome}")
    print(f"Turma: {turma}")
    print(f"Notas: {n1}, {n2}, {n3}, {n4}, {n5}")
    print(f"Média final: {media:.1f}")
    
    # Determina a situação do aluno
    print("Situação curricular do aluno: ", end="")
    if 7 <= media <= 10:
        print("Aprovado!")
    elif 5 <= media < 7:
        print("Recuperação!")
    elif 0 <= media < 5:
        print("Reprovado!")
    else:
        print("Falha no sistema. A média final está incorreta!")
    
    # Pergunta se deseja continuar
    op = input("Deseja continuar? (S/N): ")