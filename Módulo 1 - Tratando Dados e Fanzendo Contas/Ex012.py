#Desconto de produto de 5%

produto = input("Qual o produto desejado: ")
valor = float(input("Qual o valor: "))

desconto = valor*0.5

print("Produto: {}" .format(produto))
print("Valor Original: R$ {}" .format(valor))
print("Valor com Desconto R$ {:.2f}" .format(desconto))