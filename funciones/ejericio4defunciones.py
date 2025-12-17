'''Escribir una función que calcule el total de una factura tras aplicarle el IVA.
La función debe recibir la cantidad sin IVA y el porcentaje de IVA a aplicar, 
y devolver el total de la factura. Si se invoca la función sin pasarle el porcentaje de IVA,
deberá aplicar un 21%.'''

def valor ():
    vapagar = float(input("ingrese el monto que pagara ")) #forma correcta para solicitar
                                                           # para solicitar un float
    return (vapagar*21)/100 # return puede retornar algunas operaciones

print(valor()) # se imprime la funcion para que muestre el retultado retornado