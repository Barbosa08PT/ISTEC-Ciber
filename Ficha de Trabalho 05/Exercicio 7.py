lista = []
for i in range(0, 10):
    numero = int(input("Insira um numero na lista:"))
    lista.append(numero)

numpar = numero % 2 == 0
if numpar:
   print("O numero é par")

else:
 print("O numero é impar")

maior = lista[0]

for numero in lista:
    if numero > maior:
       maior = numero

 print(maior)