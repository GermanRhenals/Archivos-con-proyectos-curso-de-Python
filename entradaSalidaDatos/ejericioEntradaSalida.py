'''Realizar un programa que haga el proceso de formula general para la 
resolución de ecuaciones, sabiendo que la formula general es la que está 
en la imagen, el usuario debe ingresar los valores de “a”, “b” y “c”, y el 
programa debe hacer el proceso para que al final muestre el mensaje: 
“La solución es: <solucion>”'''
from math import sqrt 

ingresea =int(input("ingrese el primer valor "))
ingreseb =int(input("ingrese el segundo valor "))
ingresec = int(input("ingrese el tercer valor "))
x1 = 0
x2 = 0

if((ingreseb**2) - (ingresea*ingreseb*ingresec)) < 0:
    print("no se puede realiza porque no se pueden raices negativas")
else:
    x1 = (-ingreseb +sqrt((ingreseb**2) - (4-ingresea*ingresec)))/(2*ingresea)
    x2 =(-ingreseb-sqrt((ingreseb**2) - (4-ingresea*ingresec)))/(2*ingresea)
    print("la solucion es \nx1=",x1, "\n= ", x2)