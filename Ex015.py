#Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado.
#Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.

modelo = str(input("Qual modelo de carro foi alugado: "))
dia = int(input("Por quantos dias foi alugado: "))
km = int(input("Quantos Km foram percorridos: "))

aluguel = (60*dia) + (0.15*km)

print("Carro alugado: {}" .format(modelo))
print("Dias alugados: {}" .format(dia))
print("Km percorridos: {}" .format(km))

print("Total a pagar: R${:.2f}" .format(aluguel))