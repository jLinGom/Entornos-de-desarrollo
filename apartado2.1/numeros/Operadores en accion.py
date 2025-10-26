
a = int(input("Introduzca un valor "))
b = int(input("Introduzca otro valor "))

print("El resultado de sumar los valores introducidos es ", a + b)
print("El resultado de restar los valores introducidos es ", a - b)
print("El resultado de multiplicar los valores introducidos es ", a * b)
print("El resultado de dividir los valores introducidos es ", a / b)
print("El resultado entero de dividir los valores introducidos es ", a // b)
print("El porcentaje entre los valores introducidos es ", a % b)
print("El resultado de elevar el primer valor al segundo valor es ", a ** b)
a += b
print("El primer valor (despues de acumular la suma de ambos valores) equivale ahora a: ", a)