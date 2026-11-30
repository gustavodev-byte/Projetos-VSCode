#Calcule o aumento de 15% do salário

nome = input("Qual seu nome: ")
setor = input("Qual setor de atuação: ")
salario = float(input("Qual o seu salário: R$ "))

aumento = salario + (salario * 0.15 / 100)

print("Parabéns {}, você recebeu um aumento de 15%" .format(nome))

print("Nome: {}" .format(nome))
print("Setor: {}" .format(setor))
print("Salário: R$ {:.2f}" .format(aumento))