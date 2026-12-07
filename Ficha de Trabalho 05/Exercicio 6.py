lista = []

for i in range(0, 10):
    print(f"Insira um número na lista[{i}]:", end="")
    numero = int(input())
    lista.append(numero)

listaCrescente = lista.copy()
listaCrescente.sort()

print(lista)
print(listaCrescente)

if lista == listaCrescente:
    print("Crescente")
else:
    print("Decrescente")
