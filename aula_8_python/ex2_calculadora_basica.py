# Sistema de uma calculadora básica
print("## Calculadora TabajaraCorp ##")
n1 = int(input("Informe o primeiro valor inteiro: "))
operacao = input("Digite a operação matemática (+ - * /): ")
if operacao in ['+','-','*','/']:
    n2 = int(input("Informe o segundo valor inteiro: "))

    if operacao == '+':
        resultado = n1 + n2
    elif operacao == '-':
        resultado = n1 - n2
    elif operacao == '*':
        resultado = n1 * n2
    elif operacao == '/':
        # Evitar a divisão por zero
        if n2 != 0:
            resultado = n1 / n2
        else:
            resultado = "Erro: divisão por zero!"

    print("#############################")
    print(f"Resultado da operação matemática: {resultado}")

else:
    print("Você escolheu uma operação matemática que o sistema não suporta.")
    print("Tente novamente!")            