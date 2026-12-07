lista = []

numero = 0
while numero != -1:
    numero = int(input("Insira um número na lista(-1 para terminar): "))
    lista.append(numero)

lista.pop()

print(lista)