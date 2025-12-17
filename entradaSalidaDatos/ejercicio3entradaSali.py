'''Escribir un programa que solicite al usuario un vocal en minuscula, 
y luego una letra en mayúsculas. El programa debe convertir la letra 
en minúscula y la vocal en mayúscula, 
y al final, deben ser concatenadas ambas'''


vm = input("ahora, ingrese una vocar mayuscula ")
vn = input("ingrese una vocal minuscula ")

vm = vm.lower()
vn = vn.upper()

print("la cosonante fue:{}\nla Vocal fue: {}".format(vm,vn))