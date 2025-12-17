'''Realizar un programa en el cual se declaren dos valores enteros por teclado 
utilizando el método __init__. Calcular después la suma, resta, multiplicación y división. 
Utilizar un método para cada una e imprimir los resultados obtenidos. 
Llamar a la clase Calculadora.'''

class Operaciones():
    def __init__(self):
        self.valor1 = int(input("ingrese el primer valor: "))
        self.valor2 = int(input("ingrese el segundo valor: "))
        
    def suma(self):
        return self.valor1 + self.valor2
    
    def resta(self):
        return self.valor1-self.valor2
    
    def multiplicacion(self):
        return self.valor1*self.valor2

    def division(self):
        return self.valor1 /self.valor2
    
final_operaciones = Operaciones()
print(final_operaciones.suma())
print(final_operaciones.resta())
print(final_operaciones.multiplicacion())
print(final_operaciones.division())