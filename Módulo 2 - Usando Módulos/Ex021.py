#Fazer um programa que faça um sorteio e mostre a ordem dos sorteados

import random

al1 = input("Digite seu nome: ")
al2 = input("Digite seu nome: ")
al3 = input("Digite seu nome: ")
al4 = input("Digite seu nome: ")

lista = [al1,al2,al3,al4]

sorteio = random.choice(lista)# Embaralha a lista
random.shuffle(lista) # Agora você pode guardar se quiser

print("O 1° aluno(a) sorteado a se apresentar é o(a) {} " .format(sorteio))
print("Ordem de apresentação: {}" .format(lista))
