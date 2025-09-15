# Sistema para calcular o juros mensal por atraso na prestação
print("## Sistema de cobrança TabajaraCorp ##")
prestacao = float(input("Digite o valor da prestação R$ "))
tempo = int(input("Informe quantos dias a fatura está atrasada: "))
taxa = float(input("Informe a taxa de juros mensal % "))

sub = (taxa / 100) / 30

total = prestacao +((prestacao * sub)* tempo)

juros = total - prestacao

print("####################################")
print(f"Valor da prestação R$ {prestacao:.2f}")
print(f"Dias em atraso: {tempo}")
print(f"Taxa de juros cobrado % {taxa}")
print(f"Valor do juros cobrado pelo atraso R$ {juros:.2f}")
print(f"Valor total da prestação R$ {total:.2f}")