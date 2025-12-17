diccionario = {1:2 , 2:3 , 3:3 , 4:4}
diccionario2 = {4:5 , 6:7}

print(diccionario)
diccionario.pop(3) #metodo para eliminar una clave en especifico
print(diccionario)

print(diccionario.get(1)) # para mostrar una clave especifica del diccionario

diccionario.setdefault(3, 5) #metodo para agregar valor
print(diccionario)

diccionario.clear() #metodo para limpiar todo el diccionario
print(diccionario)

diccionario.update(diccionario2) # para juntar o actualizar un diccionario
print(diccionario)

diccionario2.copy() #metodo para generar una copia del diccionario
print(diccionario2)