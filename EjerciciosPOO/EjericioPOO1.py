"Realizar un programa que conste de una clase llamada Estudiante,"
" que tenga como atributos el nombre y la nota del alumno. "
"Definir los métodos para inicializar sus atributos, imprimirlos y "
"mostrar un mensaje con el resultado de la nota y si ha aprobado o no."

'''class Estudiante():
  def datos (self):
    self.nombre = input("ingres el nombre del estudiante: ")
    self.nota = int(input("ingrese la nota del estudiante: "))
    if self.nota >= 3 and self.nota <=5:
      return "el estudiante gano"
    else:
      return "El estudiante perdio o la nota no es optima para aprobar"
    
alumno = Estudiante()
print(alumno.datos())'''

# otra forma

class ElEstudiante():
  def __init__(self , nombre ,  nota):
    self.nombre = nombre
    self.nota = nota
  
  def imprimir(self):
    print("nombre: {}\nnota: {}".format(self.nombre , self.nota))

  def resultados(self):
    if self.nota < 7:
      print("Has reprobado")
    
    else:
      print("has aprobado")

estudiante1 = ElEstudiante("daniel" , 10)
estudiante1.imprimir()
estudiante1.resultados()

estudiante2 = ElEstudiante("KARLA" , 5)
estudiante1.imprimir()
estudiante2.resultados()
