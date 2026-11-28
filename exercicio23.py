# faça um programa que imprima na tela a tabuada de um numero qualquer escolhido pelo usuario
# jeito 1 de fazer

tabuada = int(input("digite um numero"))

print(f" a tabuada do {tabuada} é")

for x in range(1, 11):
    num = tabuada * x
    print(num) 