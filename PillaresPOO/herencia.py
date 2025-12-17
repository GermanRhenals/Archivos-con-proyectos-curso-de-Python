class Animales():
    def habla(self):
        print("yo soy un animal")

    def descripcion(self):
        print("yo soy un {}".format(self.animal))

class Perro(Animales):
    pass

class Abeja(Animales):
    def __init__(self ,  animal):
        self.animal = animal # aqui damos valor a la variable del print en la clase descripcion

animal = Animales()
animal.habla()

perro = Perro()
perro.habla

abeja = Abeja("Abeja")
abeja.descripcion()