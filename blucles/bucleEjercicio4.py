v1 = int(input("ingrese su primer valor "))
v2 = int(input("ingrese su segundo valor "))

for i in range (v1 , v2 , +1): # para que no termine en el numero antes de v2
    if i % 2 == 0: # para detectar numeros pares
        continue # detectar esos numero y saltarlos o ignorarlos
    print(i) # imprime el rango
