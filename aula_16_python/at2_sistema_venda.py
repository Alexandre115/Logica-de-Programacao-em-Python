# Loop externo para permitir reiniciar o processo com novo grupo
 # Inicialização das variáveis acumuladoras por mês e total geral
totalmes1 = 0.0
totalmes2 = 0.0
totalmes3 = 0.0
totalmes4 = 0.0
totalmes5 = 0.0
totalmes6 = 0.0
totalgeral = 0.0
continuar_grupo = "S"
while continuar_grupo.upper() == "S":
    
   

    print("\n## Sistema de controle de vendas ##")
    quant = int(input("Informe a quantidade de vendedores que deseja informar as vendas: "))

    # Loop para cada vendedor
    for i in range(1, quant + 1):
        print("----------------------------")
        
        # Entrada de dados do vendedor
        nome = input("Informe o nome do vendedor: ")
        mes1 = float(input("Informe o total da venda do mês de janeiro: R$ "))
        mes2 = float(input("Informe o total da venda do mês de fevereiro: R$ "))
        mes3 = float(input("Informe o total da venda do mês de março: R$ "))
        mes4 = float(input("Informe o total da venda do mês de abril: R$ "))
        mes5 = float(input("Informe o total da venda do mês de maio: R$ "))
        mes6 = float(input("Informe o total da venda do mês de junho: R$ "))

        # Atualização dos totais mensais
        totalmes1 += mes1
        totalmes2 += mes2
        totalmes3 += mes3
        totalmes4 += mes4
        totalmes5 += mes5
        totalmes6 += mes6

        # Cálculo do total e da média do semestre para o vendedor
        totalsemestre = mes1 + mes2 + mes3 + mes4 + mes5 + mes6
        mediasemestre = totalsemestre / 6
        totalgeral += totalsemestre

        # Exibição dos resultados do vendedor
        print("--------------------------------")
        print(f"Nome do vendedor: {nome}")
        print(f"Venda do mês de janeiro: R$ {mes1:.2f}")
        print(f"Venda do mês de fevereiro: R$ {mes2:.2f}")
        print(f"Venda do mês de março: R$ {mes3:.2f}")
        print(f"Venda do mês de abril: R$ {mes4:.2f}")
        print(f"Venda do mês de maio: R$ {mes5:.2f}")
        print(f"Venda do mês de junho: R$ {mes6:.2f}")
        print(f"Média da vendas dos 6 meses do vendedor: R$ {mediasemestre:.2f}")
        print(f"Soma total da venda do vendedor nos 6 meses: R$ {totalsemestre:.2f}")

        # Exibição do relatório geral da empresa
        print("\n#############################")
        print("## Resultado do faturamento semestral da empresa ##")
        print(f"{quant} vendedor(es) no mês de janeiro venderam R$ {totalmes1:.2f}")
        print(f"{quant} vendedor(es) no mês de fevereiro venderam R$ {totalmes2:.2f}")
        print(f"{quant} vendedor(es) no mês de março venderam R$ {totalmes3:.2f}")
        print(f"{quant} vendedor(es) no mês de abril venderam R$ {totalmes4:.2f}")
        print(f"{quant} vendedor(es) no mês de maio venderam R$ {totalmes5:.2f}")
        print(f"{quant} vendedor(es) no mês de junho venderam R$ {totalmes6:.2f}")
        print(f"O faturamento geral da empresa dos 6 meses foi R$ {totalgeral:.2f}")

    # Pergunta se o usuário deseja reiniciar para um novo grupo de vendedores
    continuar_grupo = input("\nDeseja cadastrar um novo grupo de vendedores? (S/N): ")