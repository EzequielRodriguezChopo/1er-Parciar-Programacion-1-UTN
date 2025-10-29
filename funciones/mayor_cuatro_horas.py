def mayor_a_cuatro_horas(vehiculos):
    """
    *Esta funcion busca aquellos autos con mas de 4 horas de estacionamiento y lo muestra* \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    retorno:
        - none
    """

    vehiculos_de_mas_horas = []
    for i in range(len(vehiculos)):
        if vehiculos[i][4] > 4:
            vehiculos_de_mas_horas += [vehiculos[i]]
    print("\nLos vehiculos con mas de 4hs de estacionamiento son:\n")
    for i in range(len(vehiculos_de_mas_horas)):
        print(vehiculos_de_mas_horas[i])
