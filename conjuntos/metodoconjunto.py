conjunto = {1, 2 , 3 , 4 , 5}
lista =[1 , 1 , 2 , 3 , 4 , 4]

print(lista)
print(conjunto)

conjunto.add(20)#para añadir un elemento al conjunto
conjunto.remove(1)# para elimina un valor del cojunto
conjunto.discard(2) # para eliminar tambien
conjunto.pop() #eliminar un valor del conjunto al azar
conjunto.update([1 , 2 , 3]) # para añadir elementos iterables 
conjunto.clear() #deja el conjuto totalmente vacio

print(conjunto)