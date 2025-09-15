'''
DESAFIO 1
CRIAR UM SISTEMA PARA UMA CORRETORA DE IMÓVEIS.
O SISTEMA DEVE SOLICITAR O NOME DO CORRETOR E O VALOR DO IMÓVEL.
APRESENTAR UMA LISTA DE COMISSÕES DE VENDA DA CORRETORA.
VALOR DO IMÓVEL SUPERIOR OU IGUAL A R$ 200.000,00, COMISSÃO DE 15%
VALOR DO IMÓVEL ENTRE R$ 150.000,00 ATE R$ 199.999,99, COMISSÃO DE 12%
VALOR DO IMÓVEL ENTRE R$ 100.000,00 ATE R$ 149.999,99, COMISSÃO DE 10%
VALOR DO IMÓVEL ABAIXO DE R$ 100.000,00 COMISSÃO DE 8%
MOSTRAR AO FINAL O NOME DO CORRETOR, VALOR DO IMÓVEL E O VALOR DA COMISSÃO.
O SISTEMA DEVE PERGUNTAR SE DESEJA CADASTRAR UM NOVO CORRETOR. SE A 
RESPOSTA FOR SIM, O SISTEMA DEVE REALIZAR O PROCEDIMENTO NOVAMENTE, 
SE A RESPOSTA FOR NÃO, O SISTEMA DEVE ENCERRAR A OPERAÇÃO
'''

# Loop enquanto o usuário desejar continuar
op = "s"
while op.lower() == "s":
    print("## Empresa de Vendas ##")    
    # Coleta informações do corretor
    nome = input("Digite o nome do corretor de imóveis: ")    
    # Coleta o valor do imóvel vendido
    venda = float(input("Digite o valor do imóvel que ele vendeu: R$ "))    
    # Determina a comissão com base no valor da venda
    if venda >= 200000:
        comissao = venda * 0.15
    elif venda >= 150000:
        comissao = venda * 0.12
    elif venda >= 100000:
        comissao = venda * 0.10
    else:
        comissao = venda * 0.08
    
    # Exibe os resultados
    print("## Informações do corretor ##")
    print(f"Nome do corretor: {nome}")
    print(f"Valor do imóvel R$ {venda:.2f}")
    print(f"Valor total da comissão da venda: R$ {comissao:.2f}")
    print("########################################")    
    # Pergunta se deseja continuar
    #op = input("Deseja continuar pesquisando? (S/N): ")
    while True:
        op = input("Deseja continuar cadastrando? (S/N): ").lower()
        if op == 's':
            break  # volta para o while op.lower() == "s"
        elif op == 'n':
            print("Fim do programa!")
            exit()  # encerra imediatamente
        else:
            print("Você digitou uma informação errada! Digite S para sim ou N para não.")