k = 13

abc = "abcdefghijklmnñopqrstuvwxyz"
diccionario = {}
n = len(abc)

for i in range (n):

    letraOriginal = abc[i]
    letraCifrada = abc[(i+k)%n]
    diccionario[letraOriginal] = letraCifrada

print(diccionario)