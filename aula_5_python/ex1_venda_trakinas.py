'''
CRIE UM SISTEMA PARA VENDA DE TRAKINAS
O SISTEMA DEVE PERGUNTAR A QUANTIDADE DE TRAKINAS QUE A PESSOA DESEJA COMPRAR.
SE A PESSOA COMPRAR UMA QUANTIDADE MENOR QUE 20 UNIDADES, O PREÇO DA TRAKINAS SERÁ R$ 4,00 A UNIDADE. AGORA SE A PESSOA COMPRAR UMA QUANTIDADE MAIOR OU IGUAL A 20 UNIDADES, O PREÇO SERÁ R$ 3,80 A UNIDADE.
AO FINAL, MOSTRAR A QUANTIDADE DE TRAKINAS COMPRADAS, O VALOR UNITÁRIO DE CADA TRAKINAS, E O VALOR TOTAL DA COMPRA
'''

print("## Atacado TabajaraCorp ##")
quantidade = int(input("Informe a quantidade de trakinas que deseja comprar: "))
print("###############################################")
print("Quantidade de trakinas compradas: ",quantidade)
print("Valor unitário da trakinas R$ ",end="")

if quantidade >= 20:
    total = quantidade * 3.80
    print("3,80")
else:
    total = quantidade * 4.00
    print("4,00")

print(f"Valor total da sua compra R$ {total:.2f}")    