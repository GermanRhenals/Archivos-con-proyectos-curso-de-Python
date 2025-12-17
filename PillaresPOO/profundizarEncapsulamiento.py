class A():
    def __init__(self):
        self._contador = 0
        self._cuenta = 0

    def incrementar(self):
        self.incrementar +=1

    def cuenta(self):
        return self._contador

a = A()
print(a._cuenta)
#print(a.cuenta)-
#a.cuenta = 20   -- Este no es un proceso correcto
#print(a.cuenta)-