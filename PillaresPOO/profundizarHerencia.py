class Animales(): # clase madre o padre
    def __init__(self , nombre): #metodo de la clase padre
        self.nombre = nombre # variable que se ingresa en el parametro

class Perro(Animales):
    def __init__(self, nombre , sonido):
        super().__init__(nombre) #forma correcta de heredar in metodo __init__
        self.sonido = sonido

perro = Perro("firulais" , "Guau!") # en la variable perro se ingresa la clase Perro con los
#parametros "Firularis y guau"
print(perro.nombre) # se imprime la variable perro con el parametro nombre que es "firulais"
print(perro.sonido) # se imprime la variable perro con el parametro sonido que es "Guau"