#Construir um Programa que leia um número Real e mostre na tela sua porção Inteira

import math

num = float(input("Digite um número Real: "))

print("O número {} tem a parte inteira {}" .format(num,int(math.fabs(num))))
