def valores():
    global num1 , num2 # esta es la forma en la que podemos romper el
    #encapsulamiento a eso se llama asignacion de variables globales
    # en otras palabras hacemos que los datos de una funcion puedan
    # usarse en cualquiera otra funcion.     
    num1 = 110
    num2 = 40
    resultado = num1 + num2
    return resultado

print(valores())
print(valores())
print(valores())

resta = num1 - num2
print(resta)

