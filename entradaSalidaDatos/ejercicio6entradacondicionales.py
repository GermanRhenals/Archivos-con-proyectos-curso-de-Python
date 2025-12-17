'''Crear un programa que permita al usuario elegir un candidato 
por el cual votar. Las posibilidades son: candidato A por el partido rojo, 
candidato B por el partido verde, candidato C por el partido azul. 
Según el candidato elegido (A, B ó C) se le debe imprimir el mensaje 
“Usted ha votado por el partido [color que corresponda al candidato elegido]”. 
Si el usuario ingresa una opción que no corresponde a ninguno de los candidatos
 disponibles, indicar “Opción errónea”.'''

candidadoa = "a"
candidatob = "b"
candidadoc = "c"
seleccan = input("ingrese si selecionara candidato a partido rojo," \
"b partido verde, c partido azul ")

if seleccan == candidadoa:
    print("Usted ha votado por el candidato", candidadoa, "del partido rojo ")
elif seleccan == candidatob:
    print("Usted ha votado por el candidato", candidatob, "del partido Verde")
elif seleccan == candidadoc:
    print("Usted ha votado por el candidato", candidadoc, "del partido azul")
else:
    print("usted ha marcado una opcion incorreca")