lista = []
comissoes = 0
for i in range(0, 11):
    comissao = float(input("Insira a comissao:"))
    lista.append(comissao)
    comissoes = comissoes + comissao

print(comissoes)