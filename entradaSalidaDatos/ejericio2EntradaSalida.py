'''Se desea tener un algoritmo que permita determinar 
y mostrar el promedio que ha obtenido un alumno en un determinado curso, 
conociendo las notas de: tres prácticas, 
el examen parcial y el examen final.'''

p1 = float(input("ingrese la primera nota de pratica "))
p2 = float(input("ingrese la primera nota de pratica "))
p3 = float(input("ingrese la primera nota de pratica "))

promep = (p1+p2+p3)/3

print("su promedio de practicas es ", promep)

ep = float(input("ingrese su nota del examen parcial "))
ef = float(input("ingrese su nota del examen final "))

promet =(promep + (2*ep) + (3*ef)) / 6

if(promet < 0):
    print("Mij@ ya conoces a yaper? ")
else:
    print("coronaste", promet)