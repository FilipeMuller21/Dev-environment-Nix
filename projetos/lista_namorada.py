# faça um programa que liste tudo que voce gosta na sua namorada

import os


# criar a lista;

lista = ["peito", "bundao", "sorriso", "personalidade"]
options = ["Sair", "Listar", "Adicionar"]

 #abre laço 
while True: 
    print("============")
    print("BEM VINDO AO PROGRAMA!\n")
    for i, opt in enumerate(options):
        print(i+1, opt)
    question = int(input("Selecione uma opçao: "))
    if question == 1:
        os.system("clear")
        print("goodbye")
        break
    elif question == 2:
        os.system("clear")
        print("listar! aqui esta a lista: ")
        for obj in lista:
            print(obj)
        print("============")

        print("te amo AMOR")
 
        print("============")
        continue
    elif question == 3:
        os.system("clear")
        print("Adicione uma coisa que gosta da sua namorada na lista")
        adicionar = input("Digite aqui o que gosta nela: ")
        lista.append(adicionar)
        continue
