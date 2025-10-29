def ordenar_descendente(vehiculos):
    """
    *Esta funcion ordena de manera descendete la lista
     segun el año de fabricacion del vehiculo* y lo muetra \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    retorno:
        - no posee un retorno
    """
    for i in range(len(vehiculos) - 1):
        for j in range(len(vehiculos) - 1 - i):
            if vehiculos[j][3] < vehiculos[j + 1][3]:
                auxiliar = vehiculos[j + 1]
                vehiculos[j + 1] = vehiculos[j]
                vehiculos[j] = auxiliar
