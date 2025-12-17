class A(): # primera clase
    def primera(self): #metodo de la primera clase
        return "Esta es la clase A" #aplicacion del metodo
    
class B(): # segunda clase
    def segunda(self): # metodo de la segunda clase
        return "Esta es la clase B" # aplicacion del metodo segunda clase
    
class C(A , B): # herencia multiple la clase C recibe los metodos de las clases A y B
    pass # accion de relleno para no dejar la clase vacia

c = C() # en la variable c se ingresa la clase C() quien recibe A y B
print(c.primera()) # se llama a el metodo primera en la instancia C que retorna "Esta es la clase A""
print(c.segunda()) # se llama a el metodo segunda en la instancia C que retorna "Esta es la clase B""
