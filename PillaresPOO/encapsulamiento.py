class A():
    # metodo no encapsulado
    def __init__(self):
        self.contador = 0

    def incrementar(self):
        self.contador +=1
    
    def cuenta(self):
        return self.contador

class B():
    #metodo en capsulado
    def __init__(self):
        self.__contador = 0

    def incrementar(self):
        self.__contador +=1
    
    def cuenta(self):
        return self.__contador

print("objeto 1")
    
a = A()
print(a.cuenta())
a.incrementar()
print(a.cuenta())
print(a.contador)

print("objeto 2")

b= B()
print (b.cuenta())
b.incrementar()
print(b.cuenta())
print(b.__contador) #forma incorrecta y con error de llamar atributos por el encapulamiento