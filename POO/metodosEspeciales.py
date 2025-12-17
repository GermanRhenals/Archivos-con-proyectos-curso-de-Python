class FabricaTelefonos():
    def __init__(self , marca , color):
        self.marca = marca
        self.color = color
        print("el objeto {} ha sido creado".format(self,marca)) # se debe usar el .format
                                                                # siempre que estes dentro de la clase
    
    def __str__(self):                                          # metodo para mejorar la descripcion
        return "el objeto es {}" .format(self.marca)            # de un objeto

    def __del__(self):                                          # metodo para destruir objetos
        print("el objeto {} ha sido destruido" ,format(self.marca))

telefono = FabricaTelefonos("Nokia" , "Negro")
print(telefono.marca)
print(telefono)