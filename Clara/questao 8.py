salario_fixo = float(input("Digite o salário fixo: "))
vendas = float(input("Digite o total de vendas: "))

comissao = vendas * 0.15
salario_final = salario_fixo + comissao

print("Salário fixo:", salario_fixo)
print("Salário final:", salario_final)
