'''Crear un programa que tenga dos funciones, una que contenga 
el area de un cuadrado con argumentos de base y altura; 
y la otra el area de un circulo con argumento de radio'''

def area_cuadrado(vase, altura):
    return (vase*altura) / 2
print(area_cuadrado(20 , 20))

def area_circulo(*radio):
    return 3.1416 * 16
print(area_circulo())

