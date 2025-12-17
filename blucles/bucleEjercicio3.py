numeros = (1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10)
print(numeros)

v1 = int(input("ingrese el primer valor "))
v2 = int(input("Ingrese el segundo valor "))

for i in range(v1 , v2):
    if v1 <= 0 or v1 >= 11 and v2 <= 0 or v2 >= 11:
        print("ingrese un valor correcto entre 1 y 10")
        break
    print("su rango es del ",i+1)
        