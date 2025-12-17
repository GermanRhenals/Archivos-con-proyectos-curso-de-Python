'''Escribir una función que reciba una muestra de números en una lista 
y devuelva su medida.'''

def lista(*tupla):
    for i in tupla: # se crea un bucle para recorrar la tupla
        print(i) # se imprimen las iteraciones del la tupla
    return len(tupla) # forma para retornar directamente la medida
                      # de la tupla
    print(len(tupla)) # se imprime el tamaño de la tupla usando ese otro
                      # metodo

print(lista(1 , 2 , 3 , 4 , 5)) # se agregar los argumentos de la lista
                                # y se imprime teniendo en cuenta el
                                #return