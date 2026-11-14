# Uma empresa decide dar aumento de 30% aos funcionários cujo salário é inferior a

# 500 reais. Escreva um programa que receba o salário de um funcionário e imprima o

# valor do salário reajustado ou uma mensagem caso o funcionário não tenha direito a

# aumento.


nome = input("digite seu nome: ")
salario = float(input("informe seu salario: "))

if salario < 500:
    salario = salario + ((salario / 100) * 30)
    print(f"seu novo salario sera de R${salario}")
else:
    print(f"seu salario continuara R${salario}")






