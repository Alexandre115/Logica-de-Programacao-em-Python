# Joginho do trigrinho
print("## Jogo tigrinho TabajaraCorp ##")
numero = int(input("Digite o número premiado: "))
# O número premiado vai ser o 6
if numero == 6:
    print("Parabéns!! Você ganhou o grande prêmio!")
else:
    print("Que peninha, você ganhou dessa vez, mas não desista!")

print("###################################")
# Agora ele vai pagar o prêmio, somente quando o número digitado for par
print("Vamos ver se você vai ganhar agora o grande prêmio")
if numero % 2 == 0:
    print("Parabéns!! Você ganhou o grande prêmio!")
else:
    print("Você não ganhou o grande prêmio, tente novamente!")