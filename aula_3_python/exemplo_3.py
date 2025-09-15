# Revenda de veículos
print("## Revenda de veículos TabajaraCorp ##")
nome = input("Informe o nome do veículo: ")
precofabrica = float(input("Informe o valor do veículo na fábrica R$ "))

imposto = 0.45
revendedor = 0.28

comi_revendedor = precofabrica * revendedor
valor_imposto = precofabrica * imposto
precofinal = precofabrica + valor_imposto + comi_revendedor

print("##############################################")
print(f"Nome do veículo: {nome}")
print(f"Valor da comissão do Revendedor R$ {comi_revendedor:.2f}")
print(f"Valor do imposto do veículo R$ {valor_imposto:.2f}")
print(f"Valor do veículo para o varejo R$ {precofinal:.2f}")