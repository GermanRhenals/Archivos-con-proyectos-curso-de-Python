'''Crear un programa con tres clases Universidad, con atributos nombre
(Donde se almacena el nombre de la Universidad). 
Otra llamada Carerra, con los atributos especialidad 
(En donde me guarda la especialidad de un estudiante). 
Una ultima llamada Estudiante, que tenga como atributos su nombre y edad. 
El programa debe imprimir la especialidad, edad, nombre y universidad de dicho estudiante 
con un objeto llamado persona.'''

class Universidad1 (): # se declara la primera clase
    def __init__(self,nombreuni): # creamo en contructor con el atributo del nombre
        self.nombreuni = nombreuni # creamos la variable

class Carrera(): # se declara la segunda clase 
    def carrea(self, especialidad): # creacion un metodo con atrubuto especialidad
        self.especialidad = especialidad # creamos su variable

class Estudiante(Universidad1, Carrera): # se declara la 3ra clase que hereda los metodos y las variables de las clases anteriores
    def datos(self, nombre, edad,): # creamos el motdo en donde tenemos los atributos nombre y edad.
        self.nombre = nombre # cremos la variable nombre.
        self.edad = edad # creamos la variable edad
        print ("mi nombres es {}, tengo {} años, mi especialidad es {}. Estudio en la {}".format(self.nombre, self.edad,self.especialidad, self.nombreuni))
        # en este mensaje con formamo tamos crear una impresion que muestre en el orden del . format la impresion que se rellenara con cada atributo
persona = Estudiante("udad Universidad Abierta y a Distancia") # guardamos la variable Estudiante y llenamos el atributo universidad
persona.carrea("sistemas") # llamamos al metodo carrera y le asigamos su atributo sistemas
persona.datos("german", 20)# llamamos al metodo datos y le asigamos el nombre y la edad.

#la impresion quedo asignada en la clase estudiante de modo que vera como el print del .formar.