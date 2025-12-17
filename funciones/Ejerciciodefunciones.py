'''Crear una funcion que pida dos numeros. Si el primero es mayor al segundo, 
el programa debe retornar el valor 1; si el segundo es mayor al primero, debe retornar 
-1; si ambos son iguales, debe retornar 0'''

def pide_nu():
    try:
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
    except ValueError:
        return "El dato es inválido"   # el usuario ingresó texto, no número

    if num1 == num2:
        return 0 
    elif num1 > num2:
        return 1
    else:
        return -1

print(pide_nu())
