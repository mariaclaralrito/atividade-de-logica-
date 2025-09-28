a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))

if a == b:
    print("Os números são iguais")
else:
    if a > b:
        print(f"{a} é maior que {b}")
    else:
        print(f"{b} é maior que {a}")
    print("Os números são diferentes")
