# criar menu de opções:

    # escolha uma opção:
    #    1) soma total
    #    2) tabuada

import os
os. system("cls" if os.name == "nt" else "clear")


# desenha o menu
print("escolha uma opção:")
print("\t1) soma total")
print("\t2) tabuada")
opcao = int(input("opção: " ))#captura a opção que o usuario digitar

if opcao == 1 :
    print("você escolhe a opção 1") 

    total = 0

    for x in range(1, 6):
        num = int(input("digite um numero: "))
        total = total + num

    print(f"soma total: {total}")
else :
    print("você escolhe a opção 2")

    tabuada = int(input("digite um numero: "))

    print(f"a tabuada do {tabuada} é:")
    for x in range(tabuada, (tabuada*10+1), tabuada):
        print(x)