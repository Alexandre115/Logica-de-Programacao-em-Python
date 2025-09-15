'''
VAMOS CRIAR UMA CALCULADORA BÁSICA
a CALCULADORA DEVE SOLICITAR UM NÚMERO INTEIRO, APÓS APRESENTAR UM MENU DE OPÇÕES DAS OPERAÇÕES BÁSICAS
1 - ADIÇÃO
2 - SUBTRAÇÃO
3 - MULTIPLICAÇÃO
4 - DIVISÃO
DEPOIS SOLICITAR O SEGUNDO NÚMERO
O SISTEMA DEVE MOSTRAR UMA MENSAGEM, CASO O USUÁRIO, ESCOLHA UMA OPÇÃO QUE NÃO EXISTE.
AO FINAL, MOSTRAR O RESULTADO DA OPERAÇÃO MATEMÁTICA
'''
print("## Calculadora em Python ##")
n1 = int(input("Digite o primeiro valor: "))
print("## Operações matemáticas ##")
print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
opcao = int(input("Escolha uma das opções: "))

if opcao <= 0 or opcao >= 5:
    print("Você escolheu uma operação matemática que não tem no sistema.")
    print("Tente novamente!")
else:
    n2 = int(input("Digite o segundo valor: "))
    print("##################################")
    if opcao == 1:
        resultado = n1 + n2
    elif opcao == 2:
        resultado = n1 - n2
    elif opcao == 3:
        resultado = n1 * n2
    else:
        resultado = n1 / n2

    print(f"Resultado da operação matemática: {resultado:.1f}")    