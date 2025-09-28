import math
r = float(input("Digite o raio do cilindro: "))
h = float(input("Digite a altura do cilindro: "))

area = 2 * math.pi * r * (h + r)
volume = math.pi * (r ** 2) * h

print("Área do cilindro:", area)
print("Volume do cilindro:", volume)
