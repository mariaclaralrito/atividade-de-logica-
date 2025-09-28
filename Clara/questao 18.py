qtd = int(input("Digite a quantidade de maçãs compradas: "))

if qtd < 12:
    preco = qtd * 0.30
else:
    preco = qtd * 0.25

print("Valor total da compra: R$", preco)
