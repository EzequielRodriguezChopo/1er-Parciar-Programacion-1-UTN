def promedio_horas_estacionadas(vehiculos):
    """
    *Esta funcion obtiene el promedio de horas estacionasdas y lo muestra* \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    retorno:
        - none
    """

    horas_totales = 0
    for i in range(len(vehiculos)):
        horas_totales += vehiculos[i][4]
    promedio = horas_totales / i
    print(f"\nEl promedio de la horas estacionadas es de: {promedio}hs")
