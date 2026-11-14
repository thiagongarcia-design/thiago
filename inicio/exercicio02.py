# 2. Receba ano de nascimento e ano atual. calcule idade e semanas

#entrada
anonascimento = int(input("digite o ano que voce nasceu: "))
anoAtual = int(input("digite o ano atual"))


#processamento
idade = anoAtual - anonascimento
idadeSemanas = 4 * 12 * idade

#saida
print(f"sua idade é: {idade} ano(s)")
print(f"sua idade em semanas: {idadeSemanas} semana(s)")