import funciones.agregar_vehiculo
import funciones.mostrar_vehiculo
import funciones.buscar_vehiculo
import funciones.ordenar_por_año
import funciones.mayor_cantidad_de_horas
import funciones.menor_cantidad_de_horas
import funciones.mayor_cuatro_horas
import funciones.promedio_horas_estacionadas
import funciones.vehiculos_ford

opcion = 6
vehiculos = []

while opcion != 0:
    print('\n------ESTACIONAMIENTO "Parking Center" -----')
    print("1. Cargar vehiculos")
    print("2. Mostrar lista completa")
    print("3. Buscar vehiculo por patente")
    print("4. Ordenar vehiculos por año")
    print("5. Vehiculo con mas horas estacionado")
    print("6. Vehiculo con menos horas estaconado")
    print("7. Cantidad de vehiculos con mas de 4 horas estacionados")
    print("8. Promedio de horas estacionadas")
    print('9. Cantidad de vehiculos con marca "Ford"')
    print("0. Salir del sistema")
    print("--------------------------------------------\n")

    opcion = int(input("Ingrese una opcion: "))

    match (opcion):
        case 1:
            funciones.agregar_vehiculo.cargar(vehiculos)
        case 2:
            funciones.mostrar_vehiculo.mostrar_vehiculos(vehiculos)
        case 3:
            funciones.buscar_vehiculo.buscar_vehiculo(vehiculos)
        case 4:
            funciones.ordenar_por_año.ordenar_descendente(vehiculos)
        case 5:
            funciones.mayor_cantidad_de_horas.mayor_cantidad_horas_est(vehiculos)
        case 6:
            funciones.menor_cantidad_de_horas.menor_cantidad_horas_est(vehiculos)
        case 7:
            funciones.mayor_cuatro_horas.mayor_a_cuatro_horas(vehiculos)
        case 8:
            funciones.promedio_horas_estacionadas.promedio_horas_estacionadas(vehiculos)
        case 9:
            funciones.vehiculos_ford.vehiculos_ford(vehiculos)
        case 0:
            print("\nPrograma terminado - Hasta luego\n")
            break
        case _:
            print("\nLa opcion ingresada es incorrecta. Intente de nuevo")
