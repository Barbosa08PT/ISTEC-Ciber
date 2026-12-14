tradutor = {
    "dog": "cachorro",
    "cat": "gato",
    "house": "casa",
    "car": "carro"
}
palavratraduzir = input("Palavra em inglês para traduzir:" )

if palavratraduzir in tradutor:
    print(tradutor[palavratraduzir])
else:
    print("a tradução não corresponde")
