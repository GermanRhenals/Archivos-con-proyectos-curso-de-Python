'''class FabricaTelefonos():
    marca = "Samsung"

    def ElaborarHuawei(self):
        self.marca = "Huawei" # self sirve para englobar, indenticiar los datos de ese objeto
                              # en la clase

telefono = FabricaTelefonos()
telefono.ElaborarHuawei()
print(telefono.marca)'''

class FabricaTelefonos():
    def __init__(self , marca , color): # init es parte de los metodos por defecto de Python y sirve como
                                        # contructor para generar arranques inmediatos a objetos
        self.marca = marca
        self.color = color

telefono = FabricaTelefonos('Huawei' , "Azul")

print(telefono.marca)
print(telefono.color)