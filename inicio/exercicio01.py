#receba a idade em anos e imprima em meses, dias, horas e minutos.

#padrões de escritas de variaveis, funções etc em programação
#pascal case -idade da pascoa - maiuscula desde a primeira palavra
#camel case - idade da pascoa - maiuscula desde a segunda palavra
#snake case - idade_da_pascoa - underline para separar cada plavra
#kebec case - 

#numeros, txtos e boolenos
#entrada
idade = int(input("digite a idade")) #pega o texto e converte para numero inteiro

#processamento
idadeEmmeses = idade * 12
idadeEmdias = idade * 365
idadeEmhoras = idade * 365 * 24
idadeEmminutos = idade * idadeEmdias


#saida
print() # pular linha
print(f"sua idade em meses é: {idadeEmmeses} meses 🔥")
print(f"sua idade em dias é: {idadeEmdias} dias👌")
print(f"sua idade em horas é: {idadeEmhoras} horas 😁")
print(f"sua idade em minutos é: {idadeEmminutos} minutos")