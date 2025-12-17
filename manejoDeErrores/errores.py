while True:
    try:
     edad = int(input("ingrese su edad: "))
     print("ingrese su edad")
     break
    except:
        print("Ingresaste un valor erroneo")
    finally:
       print("La ejecucion ha finalizado")