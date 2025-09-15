# Programa para classificar jogadores em categorias de futebol

print("## Escolinha de futebol Bola Furada ##")
nome = input("Informe o nome do jogador: ")
idade = int(input("Informe a idade do jogador para verificar a categoria: "))

print("######################################")

# Verifica a faixa etária e exibe a categoria apenas se válida
match idade:
    case idade if idade < 5:
        print("VOCÊ É MUITO NOVO PARA SER JOGADOR!")
    case idade if 5 <= idade <= 10:
        '''
        idade if 5 <= idade <= 10
        verificar se a idade está dentro de um intervalo
        Essa forma é chamada de comparação encadeada (chained comparison) 
        e é totalmente válida em Python
        '''
        print(f"Nome do jogador: {nome}")
        print("Categoria: Infantil!")
    case idade if 11 <= idade <= 15:
        print(f"Nome do jogador: {nome}")
        print("Categoria: Juvenil!")
    case idade if 16 <= idade <= 20:
        print(f"Nome do jogador: {nome}")
        print("Categoria: Junior!")
    case idade if 21 <= idade <= 25:
        print(f"Nome do jogador: {nome}")
        print("Categoria: Profissional!")
    case _:
        print("VOCÊ ESTÁ MUITO VELHO PARA JOGAR FUTEBOL, CONTINUE ESTUDANDO PYTHON!")