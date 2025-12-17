'''Escribir una tupla con los meses del año,
luego, pide al usuario un numero, el que haya ingresado, es el mes que debe mostrar en la tupla'''
 
tupla = ("mes no existe","Ener" , "Feb" , "Marz" , "Abril" , "May" , "Jun" , "Jul" , "Agos" , "Sep" , "Oct" , "Nov" , "Dic")

dato = int(input("ingrese un numero para concer el mes al que hace referencia "))

if dato >= 1 and dato <= 12:
    print(tupla[dato])
else:
    print("este numero no existe")