# 8) Faça um programa que receba o nome, cargo e salario de um funcionario. Se o
# funcionario ganhar abaixo de 1000 reais, calcule o salario acrescido de 10%. Ao final=
# exiba o nome, o cargo e o salario desse funcionario.

nome = input("digite seu nome: ")
cargo = input("digite seu cargo ")
salario = float(input("informe se salario "))

if salario < 1000: 
    salario = salario + ((salario / 100) * 10)
    print (f"{nome}, seu novo salario é 600")
else:
    print(f"seu salario continuara R$(salario)")

    # processamento
    if salario < 1000 : #true
        salario = salario * 1,10
    else :
        print("salario sem direito ao reajuste")
        print(f"nome: {nome}")
        print(f"cargo: {cargo}")
        primt(f"novo salario: {salario:.2f}")

        else : #false - exibe salario atual, sem reajuste
print("salario sem direito ao reajuste")
print(f"nome: {nome}")
print(f"cargo: {cargo}")
print(f"salario: {salario:.2f}")
# saida
