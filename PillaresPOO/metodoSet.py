class A():
    def __init__(self):
        self._cuenta = 0
        self._contador = 0

    @property # con esto le decimos que es un get que podra ser llamado como si fuera un atributo
    #siver para elimnar los parentecis del metodo cuando se imprime
    def cuenta(self):  # este es el metodo get
        return self._cuenta
    
    @cuenta.setter # forma de usar el metodo set
    def cuenta(self , cuenta): # lleva un parametro nuevo lo que diferencia la sintaxis 
        self._cuenta = cuenta

    @property
    def contador(self):
        return self._contador
    
    @contador.setter
    def contador(self , contador):
        self._contador = contador

a = A()
#print(a.cuenta()) # esta es la buena practica en Python sin  @property

print(a.cuenta) # forma correcta de llamar los metodos sin los parentecis gracias al @property
a.cuenta = 20   # en un metodo set primero modificamos el valor
print(a.cuenta) # una vez que este modificado si podemos imprimir nuevamente

print(a._contador)
a.contador +=1
print(a.contador)