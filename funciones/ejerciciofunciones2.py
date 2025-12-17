'''Escribir una función que reciba un número entero positivo y devuelva su factorial.'''
import math #importamos la clase math
num = int(input("ingrese un numero ")) #solicitamos al usuario el numero a ingresar

def Mostrar_factoria(): #se crea la funcion factorial
    if num > 0 : # condicion para tener enteros
        resultado = math.factorial(num) #operacion para tomar el factorial de ese num
        print(f"El factorial de {num} es: {resultado}") #Permite insertar valores de variables 
                         #directamente dentro del texto usando llaves {}
    else:
        print("debe imprimir solo numeros enteros positivos")#mensaje para num negativos

Mostrar_factoria() #llamamos a la funcion que tiene como final mostrar el factorial