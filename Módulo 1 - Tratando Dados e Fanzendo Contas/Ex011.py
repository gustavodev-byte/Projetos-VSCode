#Calcule a área de uma parede e a quantidade de tinta necessária

l = int(input("Digite a largura de uma parede: "))
c = int(input("Digite o comprimento dela: "))

area = l * c
tinta = area / 2

print("Área = {}" .format(area))
print("Tinta necessária = {:.0f}" .format(tinta), "L")