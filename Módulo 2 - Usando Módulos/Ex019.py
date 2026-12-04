#Fazer um programa que leia o ângulo digitado pelo usuário e mostrar na tela os valores do seno, cosseno e tangente.

import math

angulo = float(input("Digite o ângulo escolhido: "))

# Convite: As funções trigonométricas do Python (sin, cos, tan) trabalham com radianos.
# Por isso, usamos math.radians() para converter graus para radianos.

angulo_radiano = math.radians(angulo)

s = math.sin(angulo_radiano)
c = math.cos(angulo_radiano)
t = math.tan(angulo_radiano)


print("ÂNGULO TOTAL: {:.2f}" .format(angulo))
print("SENO: {:.2f}" .format(s))
print("COSSENO: {:.2f}" .format(c))
print("TANGENTE: {:.2f}" .format(t))