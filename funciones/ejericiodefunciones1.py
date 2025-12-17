'''Crear un programa que tenga una lista, luego crear una funcion con la cual
se van a pedir numeros al usuario para agregar a la lista.
Debes crear una segunda funcion en donde se ordenen 
los numeros pares e impares dentro de dos listas nuevas'''

lista = [] # lista vacia
dingresados = int(input("ingrese la cantidad de numeros que desea agregar ")) 
# con la expresion de arriba tomamos el mataño de la lista

def llenando (): #funcion en donde se operara el llenado de la lista
        if dingresados <0 : #condicon para que la lista no tenga valores menos que creo
           print("no se puede llegar la lista con datos menores que 0") # menores que cero
        else:
            for i in range(dingresados): # se crea un rango del tamaño de la cantidad 
                 #expresada por el usuario
                 valor = int(input(f"Ingrese el valor {i + 1}: ")) #Es una cadena 
                 #formateada (f-string). El prefijo f permite insertar expresiones 
                 # #dentro de {} que se evalúan y se convierten a texto.
                 lista.append(valor) # se agregan los valores a la lista

def pares(): # nueva funcion
    pares =[] #lista tempral
    for numero in lista: # iteracion del tamaño del bucle
         if numero % 2 ==0: # operacion para encontrar numeros pares
              pares.append(numero)# agregando los valores pares en la lista nueva
         else: numero % 3 ==0 # encontrar numero que sean disibles por tres 
         #por ende no son pares
    print("Números pares ordenados de menor a mayor:") # imprime un mensaje
    print(sorted(pares)) # imprime los numeros pares dentro de lista

def impares(): #3ra funcion
     impares =[] #lista para los numeros impares
     for num in lista: #intericion o bucle para recorer la lista principal
          if num % 2 != 0: #formula para encontrar todos los impares
               impares.append(num) #agregando los impares a la nueva lista
          else: num % 2 ==0 # como estamos buscando impares la condicion
          #contraria seria encontrar los pares
     print("Números impares ordenados de menor a mayor:") #imprimir mensaje
     print(sorted(impares)) #imprimiendo lista con los impares 
     
llenando() #primera funcion en la que se llena la lista
pares() # segunda funcion en la que muestran los pares
impares() # tercera funcion en la que muestran los impares 




        
   
        
