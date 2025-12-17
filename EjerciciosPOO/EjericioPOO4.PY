'''Crear una clase llamada Marino(), con un metodo que sea hablar, 
en donde muestre un mensaje que diga "Hola...". Luego, crear una clase Pulpo() que herede Marino, 
pero modificar el mensaje de hablar por "Soy un Pulpo". Por ultimo, crear una clase Foca(), 
heredada de Marino, pero que tenga un atributo nuevo llamado mensaje y 
que muestre ese mesjae como parametro'''

class Marino(): # se define la primera clase
    def hablar(self): # primer metodo o parametro
        print("hola ...") # primera impresion

class Pulpo(Marino): # se define la segunda clase
    def hablar(self): # crea el nuevo metodo que sera modificado
        print("Soy un Pulpo") # se imprime el nuevo resultado

class Foca(Marino): # se define la 3ra clase
    def hablar(self,mensaje): # ingresamos el medoto modificado
        self.mensaje = mensaje # se determina una variable
        print(self.mensaje) # se imprime la variable 
        
marinom = Marino() # se guarda la primera clase 
marinom.hablar() # se muestra su impresion

polpu = Pulpo() # se guarda la segunda clase
polpu.hablar() # se muestra la impresion luego de la modifiacion

focam = Foca() # se guarda la tercera luego de su modificacion
focam.hablar("Hola soy una foca bro") # se muestra el nuevo mensaje 

