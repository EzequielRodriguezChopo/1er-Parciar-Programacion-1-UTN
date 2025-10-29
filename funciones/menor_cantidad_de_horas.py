def menor_cantidad_horas_est(vehiculos):
    """
    *Esta funcion obtiene el vehiculo con menor cantidad de horas estacionado y lo muesta* \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    retorno:
        - no posee un retorno
    """
    mayor_valor = 99999999999999999999
    for i in range(len(vehiculos)):
        if vehiculos[i][4] < mayor_valor:
            vehiculo_menor_horas = vehiculos[i]
            mayor_valor = vehiculos[i][4]
        pass
    print(f"\nEl vehiculo con menor cantidad de horas es {vehiculo_menor_horas}")
