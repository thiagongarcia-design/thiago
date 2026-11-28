# 21) Faça um programa que receba 15 numeros inteiros e imprima na tela

total = 0#7

for x in range(1, 16):   
    n = int (input("digite um numero: "))
    total = total + n

print(f"soma total: {total}")