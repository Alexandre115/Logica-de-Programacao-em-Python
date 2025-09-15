# Programa para calcular o aumento salarial, com base na categoria
print("## Sistema de aumento salarial ##")
salario = float(input("Informe o salário do funcionário R$ "))
cat = input("Informe a categoria de aumento salarials para o funcionário (A, B ou C):").upper()

# Função upper() converte o caracter para maiúsculo
# if cat == 'A' or cat == 'B' or cat == 'C':
if cat in ['A','B','C']:
    print("#####################################")
    print(f"Salário atual do funcionário R$ {salario:.2f}")
    print(f"Categoria de aumento salarial: {cat}")
    
    match cat:
        case 'A':
            aumento = 0.50 * salario
        case 'B':
            aumento = 0.30 * salario
        case 'C':
            aumento = 0.10 * salario    

    salarioNovo = salario + aumento
    print(f"O funcionário vai receber um aumento de R$ {aumento:.2f}")
    print(f"Salário bruto do funcionário com o aumento R$ {salarioNovo:.2f}")
else:
    print("Categoria de aumento salarial inválido!")