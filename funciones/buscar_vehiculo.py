def buscar_vehiculo(vehiculos):
    """
    *Esta funcion busca un vehiculo en la lista* \n
    # Argumentos
        - vehiculos: Base de datos de vehiculos
    retorno:
        - none
    """
    patente_buscada = str(input("Ingrese la patente a buscar: "))
    for i in range(len(vehiculos)):
        if patente_buscada == vehiculos[i][0]:
            print(f"Vehiculo encontrado: {vehiculos[i]}")
            return
    print("No se encontro el vehiculo deseado")
