
actual = 2025 

while True: #este comando crea un bucle infinito hasta que se cumpla (true) y terminemos con BREAK
    try:
        año = int(input("Diga el año de su nacimiento: "))
        edad = actual - año
        print("Su edad actual es", edad, "años.")
        break #esto hace que si todo ha ido bien, termine el programa
    except ValueError: #valueError me dice que el error que puede ocurrir es referente al valor introducido
        print("Introduce un año válido: ej. 1995")