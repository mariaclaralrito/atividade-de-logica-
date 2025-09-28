import math

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

D = b**2 - 4*a*c
print("Discriminante (D):", D)

if D < 0:
    print("Não há solução real, pois a raiz quadrada de número negativo não existe.")
elif D == 0:
    x = -b / (2*a)
    print("Duas raízes reais iguais:", x)
else:
    x1 = (-b + math.sqrt(D)) / (2*a)
    x2 = (-b - math.sqrt(D)) / (2*a)
    print("Duas raízes reais distintas:")
    print("x1 =", x1)
    print("x2 =", x2)

