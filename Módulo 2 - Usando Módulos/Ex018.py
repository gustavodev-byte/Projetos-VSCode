#programa que calcula o cateto oposto e adjacente de um triângulo retângulo, e no final mostre a hipotenusa

import math

cat1 = float(input("Digite o Cateto oposto: "))
cat2 = float(input("Digite o Cateto Adjacente: "))

hip = math.hypot(cat1,cat2)

print("Cateto Oposto: {}" .format(cat1))
print("Cateto Adjacente: {}" .format(cat2))
print("A hipotenusa com base nessas medidas é {:.2f}" .format(hip))

