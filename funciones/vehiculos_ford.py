def vehiculos_ford(vehiculos):
    """
    *Esta funcion busca la cantidad de veces que aparace un vehiculo marca Ford y lo muestra* \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    retorno:
        - none
    """

    acumulador = 0
    for i in range(len(vehiculos)):
        if vehiculos[i][1] == "Ford":
            acumulador += 1
    print(f"\nLa cantidad de vehiculos Ford es de: {acumulador}")
