# Sistema de cobrança de prestações
# Calcular o valor da prestação com o juros por atraso
print("## Lojas TabajaraCorp ##")
prestacao = float(input("Digite o valor da prestação R$ "))
tempo = int(input("Digite quantos dias a prestação venceu: "))

taxa = 0.02

total = prestacao +((prestacao * taxa) * tempo)
juros = total - prestacao
print("####################################")
print(f"Valor da prestação R$ {prestacao:.2f}")
print(f"Quantidade de dias em atraso: {tempo}")
print(f"Valor do juros cobrado R$ {juros:.2f}")
print(f"Total da prestação a pagar R$ {total:.2f}")