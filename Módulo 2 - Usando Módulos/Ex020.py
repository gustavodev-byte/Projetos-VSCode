#Fazer um Programa que faça um sorteio entre aluno

import random

al1 = input("Digite seu nome: ")
al2 = input("Digite seu nome: ")
al3 = input("Digite seu nome: ")
al4 = input("Digite seu nome: ")

lista = [al4,al2,al3,al1]

sorteio = random.choice(lista)

print("O aluno(a) sorteado foi o(a) {}" .format(sorteio))

