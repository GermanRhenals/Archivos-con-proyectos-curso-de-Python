multiplo = int(input("ingrese el numero para crear su tabla de multiplicar: \n "))
i = 0
multi = 0

while i <=10:
    multi = multiplo*i
    print("{} x {} = {}".format(multiplo , i , multi))
    i+=1

