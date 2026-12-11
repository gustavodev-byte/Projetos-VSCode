#Esse programa utiliza métodos de strings para analisar o nome digitado pelo usuário.

nome = str(input("Digite seu nome completo: ")).strip()

print("Seu nome em maiúsculas é {}" .format(nome.upper()))
print("Seu nome em minúsculas é {}" .format(nome.lower()))
print("Seu nome ao todo {} letras" .format(len(nome) - nome.count(" ")))