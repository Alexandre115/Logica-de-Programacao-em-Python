print("## Sistema para verificar o número maior ##")
v1 = int(input("Digite o primeiro número: "))
v2 = int(input("Digite o segundo número: "))

if v1 > v2:
    print("O valor de V1: ",v1," é maior que v2:",v2)
elif v2 > v1:
    print("O valor de v2: ",v2," é maior que v1: ",v1)
else:
    print("O valor de v1: ",v1," e v2: ",v2," são iguais.")