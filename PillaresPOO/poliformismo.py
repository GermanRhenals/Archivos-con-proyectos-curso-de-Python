class Animales(): # tenemos la primera clase
    def __init__(self ,  mensaje): # metodo de la primera
        self.mensaje = mensaje # crearacion de variable mensaje

    def hablar(self): # segundo metodo
        print(self.mensaje) # impresion del mensaje

class Perro(Animales): # segunda clase hereda de la primera
    def hablar(self): # # se modifica el metodo de la primera clase Poliformismo
        print("yo hago Guau!") #se imprime el nuevo resulado

class Pez(Animales): # 3ra clase hereda de la primera
    def hablar(self): # se modifica nuevamente el metodo
        print("yo no hablo yo nado") # se imprime el nuevo resulado

perro = Perro("Guau!") #guardamos en la variable perro la clase Perro con el parametro "Guau!"
perro.hablar() #llamamos el metodo hablar pero imprime el mensaje fijo en la seguna clase

animal = Animales("Miau") # creamos la variable animal y se agregamos la clase Animales
animal.hablar() # llamamos el metodo hablar de la clase Animales de modo que en este caso el
#metodo no se modifica si no que se cambia mensaje por el parametro "Miau"

pez = Pez("nada") # se crea la varianle pez y le guardamos la clase Pez con el parametro "nada"
pez.hablar() # como modificamos el metodo hablar en la clase Pez entonces imprime 
# "yo no hablo no "nada""