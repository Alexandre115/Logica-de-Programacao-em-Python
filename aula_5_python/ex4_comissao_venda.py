'''
O SISTEMA DEVE SOLICITAR O NOME DO CORRETOR, E O VALOR DO IMÓVEL.
AO FINAL, O SISTEMA DEVE MOSTRAR O NOME DO CORRETOR, O VALOR DO IMÓVEL E A COMISSÃO DE VENDA DO CORRETOR.
IMÓVEL COM O VALOR SUPERIOR A 100.000, A COMISSÃO DE VENDA DO CORRETOR SERÁ DE 20%
IMÓVEL COM O VALOR SUPERIOR A 50.000 ATÉ 100.00, A COMISSÃO DE VENDA DO CORRETOR SERÁ DE 18%.
IMÓVEL COM O VALOR SUPERIOR A 30.000 ATÉ 49.999, A COMISSÃO DE VENDA DO CORRETOR SERÁ DE 15%
IMÓVEL COM O VALOR FOR IGUAL OU ABAIXO DE 30.000, A COMISSÃO DE VENDA DO CORRETOR SERÁ DE 10%

'''
# Seção de Comandos
# Solicita o nome do corretor
nome = input("Digite o nome do corretor: ")
# Solicita o valor do imóvel
venda = float(input("Digite o valor do imóvel: R$ "))
# Lógica para calcular a comissão
if venda > 100000:
    comissao = venda * 0.20  # Comissão de 20% se a venda for maior ou igual a 50.000
elif venda > 50000:
    comissao = venda * 0.18  # Comissão de 18% se a venda for maior ou igual a 30.000
elif venda > 30000:
    comissao = venda * 0.15  # Comissão de 15% se a venda for menor que 30.000
else:
    comissao = venda * 0.10  # Comissão de 10% se a venda for menor que 30.000

# Exibe as informações
print("\nNome do corretor:", nome)
print(f"Valor do imóvel R$ {venda:.2f}")
print(f"Valor total da comissão da venda: R$ {comissao:.2f}")
