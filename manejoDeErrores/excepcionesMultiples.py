'''while True:
    try:
        num1 = int(input("ingrese un numero "))
        resultado = 10 / num1
        print(resultado)
        break
    except ZeroDivisionError:
        print("no se puede dividir estre cero")'''

'''while True:
    try:
        edad = int(input("ingresa tu edad "))
        print("tuedad es: " , edad)
        break
    except ValueError:
        print(" has colocado un valor erroneo")'''

while True:
    try:
        edad = int(input("ingresa tu edad "))
        print("tuedad es: " , edad)
        break
    except KeyboardInterrupt:
        print(" \n has cancelado la ejecicion")
        break