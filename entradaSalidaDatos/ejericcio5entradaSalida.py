'''Escribe un programa que pida dos palabras y diga si riman o no. 
Si coinciden las tres últimas letras tiene que decir que riman. 
Si coinciden sólo las dos últimas tiene que decir que riman un poco
y si no, que no riman.'''

p1 = input("Ingrese su palabra: ")
p2 = input("ingrese su segunda palabra ")

if p1[-3: ] == p2[-3: ]:
    print("las palarbas riman")
elif p1.lower()[-2: ] == p2.lower()[-2: ]:
    print("riman un poco")
else:
    print("esto no rima rey")