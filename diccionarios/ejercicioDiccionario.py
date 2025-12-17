diccionario = {"Guatemala": "Ciudad de Guatemala", "El Salvador": "San Salvador", "Honduras": "Honduras","Nicaragua": "Managua", "Costa Rica": "San Jose", "Panama": "Panama", "Argentina": "Buenos Aires", "Colombia": "Bogota", "Venezuela": "Caracas", "España": "Madrid"}

pais = input('ingrese un pais para conocer su capital ')

letra = pais.capitalize() in diccionario

if letra == True:
    print(diccionario[pais.capitalize()])
else:
    print(' el pais no se encuentra en el diccionario ') #optener y comprar un valor por consola 