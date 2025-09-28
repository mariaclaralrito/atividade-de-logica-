valor_compra = float(input("Digite o valor da compra: "))
valor_pago = float(input("Digite o valor pago: "))

troco = valor_pago - valor_compra
print("Troco:", troco)

moedas_cedulas = [100, 50, 20, 10, 5, 2, 1,
                  0.50, 0.25, 0.10, 0.05, 0.01]

for item in moedas_cedulas:
    qtd = int(troco // item)
    troco = round(troco % item, 2)  
    if qtd > 0:
        tipo = "cédula" if item >= 1 else "moeda"
        print(f"{qtd} {tipo}(s) de {item}")
