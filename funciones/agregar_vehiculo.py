def cargar(vehiculos):
    """
    *Esta funcion agrega vehiculos a la lista* \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    """
    patente = str(input("Ingrese la patente del vehiculo: "))
    marca = str(input("Ingrese la marca del vehiculo: "))
    modelo = str(input("Ingrese el modelo del vehiculo: "))
    año = int(input("Ingrese el año de fabricacion del vehiculo: "))
    horas = int(input("Ingrese la horas estacionado: "))
    nuevo_vehiculo = [patente, marca, modelo, año, horas]
    vehiculos += [nuevo_vehiculo]
    return
