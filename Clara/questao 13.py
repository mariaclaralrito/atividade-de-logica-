preco_fabrica = float(input("Digite o preço de fábrica do automóvel: "))

impostos = preco_fabrica * 0.45
revendedor = preco_fabrica * 0.28
preco_final = preco_fabrica + impostos + revendedor

print("Preço final do automóvel:", preco_final)