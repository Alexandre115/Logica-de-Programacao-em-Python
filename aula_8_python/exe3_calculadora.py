# Sistema de uma calculadora
print("## Calculadora básica ##")
n1 = int(input("Informe um número: "))
operacao = input("Informe a operação matemática (+ - * /): ")
n2 = int(input("Informe o segundo número: "))

print("############################################")
match operacao:
    case '+':
        resultado = n1 + n2
    case '-':
        resultado = n1 - n2
    case '*':
        resultado = n1 * n2
    case '/':
        if n2 != 0:
            resultado = n1 / n2
        else:
            resultado = ("Erro: divisão por zero!")
    case _:
        print("Você escolheu uma operação matemática errada!")
        print("Tente novamente!")    
        resultado = None

if resultado is not None:
    print(f"Resultado da operação matemática: {resultado}")                
