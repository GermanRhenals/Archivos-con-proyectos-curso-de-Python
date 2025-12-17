def entero(): # se define una funcion
    print('este es un dato entero:') #se imprime un valor
    return 10 # valor a retornar
    

def decimal():
    print(" este es un dato decimal")
    return 99.99

def frase():
    return "mi nombre es German Rhenals" # se puende retornar caracteres sin el 
                                        #parentecis pero no sin comillas

def asignacion():
    return 1 , 2 , 3 , 4 , 5 # de esta forma se torna una lista o varios datos                                 


a , b , d , c , e = asignacion() #asi asignamos los valores de la funcion 
                                #a cada variable

print(entero())# como la funcion esta retornando 10 y el print entonces mostrara
                # ambos datos 
print(decimal()) 

print(frase())

# en el inferior bloque de funciones se imprimes los valores asigados 
# provenientes de la funcion asignacion
print(a)
print(b)
print(c)
print(d)
print(e)