'''Escribir una tupla que tenga las letras del alfabeto. Luego, debes pedir al usuario un número,
 el que haya ingresado, es la letra que debe imprimir el programa'''

tupla = ("esta letra no existe" , "a" , "e" , "i" , "o" , "u")

numero = int(input("ingrese el numero para conocer a que letra hacer referencia "))

if numero >= 1 and numero <= 5:
    print(tupla[numero])
else:
    print("sea serio")