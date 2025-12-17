class A():
    def __init__(self):
        self._cuenta = 0
        self._contador = 0

    @property # con esto le decimos que es un get que podra ser llamado como si fuera un atributo
    #siver para elimnar los parentecis del metodo cuando se imprime
    def cuenta(self):  # este es el metodo get
        return self._cuenta
    
    @property
    def contador(self):
        return self._contador

a = A()
#print(a.cuenta()) # esta es la buena practica en Python sin  @property

print(a.cuenta) # forma correcta de llamar los metodos sin los parentecis gracias al @property
print(a._contador)