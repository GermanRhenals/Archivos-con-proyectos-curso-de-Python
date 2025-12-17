def argumento(*num): # agregar ese asterisco * en la variable entonces
                     # esa variable se convierte en una tupla
                     # demodo que podra agregarle valores diferentes
                     # y dejamos como def argumento(num): entonces solo
                     # podras agregar un valor sin importar el tipo
                     # de argumento se asigara automaticamente  
    return type(num)

print(argumento(10))