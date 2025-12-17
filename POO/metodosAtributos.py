class FabricaTelefonos():
    marca = "Huawei"      #-
    color = "Negro"       # -
    memoriaRam = 32       #   - Estos son los atributos
    almacenamiento = 128  # -
    camara = "40 mpx"     #-

    def llamar(self ,  mensaje): # metodo de instancia
        return mensaje

    def escucharMusica(self):
        print("Estas escuchando musica")       

telefono =  FabricaTelefonos()
telefono.marca # se agrega el atributo de marca al telefono
telefono.color
telefono.almacenamiento
telefono.camara
telefono.memoriaRam
print(telefono.marca)
print(telefono.color)
print(telefono.almacenamiento)

print(telefono.llamar("hola, ¿Con Dorian?")) # forma de contestar
telefono.escucharMusica()