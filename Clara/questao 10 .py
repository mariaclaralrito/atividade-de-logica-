valor = int(input("Digite o valor a ser sacado: "))

cedulas = [100, 50, 20, 10, 5, 2, 1]
for cedula in cedulas:
    qtd = valor // cedula
    valor %= cedula
    if qtd > 0:
        print(f"{qtd} cédula(s) de {cedula}")
