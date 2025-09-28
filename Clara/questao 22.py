a = int(input("Digite o primeiro valor: "))
b = int(input("Digite o segundo valor: "))

print("Escolha a operação:")
print("1 - Adição")
print("2 - Subtração")
print("3 - Divisão")
print("4 - Multiplicação")

op = int(input("Digite a opção: "))

if op == 1:
    print("Resultado:", a + b)
elif op == 2:
    print("Resultado:", a - b)
elif op == 3:
    if b != 0:
        print("Resultado:", a / b)
    else:
        print("Erro: divisão por zero")
elif op == 4:
    print("Resultado:", a * b)
else:
    print("Operação inválida")
