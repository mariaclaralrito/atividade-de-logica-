classe = input("Digite a classe do consumidor (A, B ou C): ").upper()
consumo = float(input("Digite o consumo em KWh: "))

# Definição das tarifas
if classe == "A":
    tarifa = 0.5
elif classe == "B":
    tarifa = 0.8
elif classe == "C":
    tarifa = 1.0
else:
    print("Classe inválida!")
    exit()

VF = consumo * tarifa
ICMS = 0.3 * VF
VP = VF + ICMS

print("Classe do consumidor:", classe)
print("Consumo (KWh):", consumo)
print("Valor de fornecimento (VF): R$", VF)
print("ICMS (30%): R$", ICMS)
print("Valor a pagar (VP): R$", VP)
