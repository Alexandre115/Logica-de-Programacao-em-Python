# Sistema de conversão de moedas
print("## Casa de Câmbio TabajaraCorp ##")

reais = float(input("Informe o valor em reais R$ "))
cotacaoDolar = float(input("Informe o valor da cotação do dolar hoje R$ "))
conversaoDolar = reais / cotacaoDolar
print(f"Valor da conversão para dolar $ {conversaoDolar:.2f}")

print("##################################")
dolar = float(input("Informe o valor em dolar $ "))
conversaoReais = dolar * cotacaoDolar
print(f"Valor da conversão para reais R$ {conversaoReais:.2f}")

print("##########################################")
reais = float(input("Informe o valor em reais R$ "))
euro = float(input("Informe a cotação do Euro hoje R$ "))
conversaoEuro = reais / euro
print(f"Valor da conversão para Euro € {conversaoEuro:.2f}")