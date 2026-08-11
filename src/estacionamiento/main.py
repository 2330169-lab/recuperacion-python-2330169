"""Punto de entrada del sistema de gestión de estacionamiento.

Contiene el menú principal, la captura de información y la
interacción con el usuario. La lógica de negocio se encuentra
en el módulo services.py y la entidad principal en models.py.
"""

from estacionamiento import services
from estacionamiento.models import VehiculoEstacionado

TARIFA_POR_HORA_DEFECTO = 15.0


def leer_numero(mensaje: str) -> float | None:
    """Pide un número al usuario. Devuelve None si la entrada no es válida."""
    texto = input(mensaje).strip()
    try:
        return float(texto)
    except ValueError:
        print("Debes introducir un número válido.\n")
        return None


def registrar_vehiculo_interactivo(vehiculos: list[VehiculoEstacionado]) -> None:
    """Captura los datos de un vehículo y lo registra en la lista."""
    placa = input("Placa del vehículo: ")
    propietario = input("Nombre del propietario: ")

    horas = leer_numero("Horas de estancia: ")
    if horas is None:
        return

    tarifa_texto = input(
        f"Tarifa por hora (Enter para usar ${TARIFA_POR_HORA_DEFECTO:.2f}): "
    ).strip()
    tarifa = TARIFA_POR_HORA_DEFECTO if tarifa_texto == "" else None
    if tarifa is None:
        try:
            tarifa = float(tarifa_texto)
        except ValueError:
            print("Tarifa no válida.\n")
            return

    folio = services.generar_folio(vehiculos)

    try:
        vehiculo = services.registrar_vehiculo(
            vehiculos, folio, placa, propietario, horas, tarifa
        )
    except ValueError as error:
        print(f"No se pudo registrar el vehículo: {error}\n")
        return

    print(f"\nVehículo registrado con folio {vehiculo.folio}.\n")


def listar_vehiculos(vehiculos: list[VehiculoEstacionado]) -> None:
    """Muestra todos los vehículos registrados."""
    if not vehiculos:
        print("No hay vehículos registrados.\n")
        return

    print("\n--- Vehículos registrados ---")
    for vehiculo in vehiculos:
        costo = services.calcular_costo_estancia(vehiculo)
        print(
            f"Folio: {vehiculo.folio} | Placa: {vehiculo.placa} | "
            f"Propietario: {vehiculo.propietario} | Horas: {vehiculo.horas} | "
            f"Tarifa/hora: ${vehiculo.tarifa_por_hora:.2f} | Costo: ${costo:.2f}"
        )
    print()


def buscar_vehiculo_interactivo(vehiculos: list[VehiculoEstacionado]) -> None:
    """Pide un folio y muestra el vehículo correspondiente, si existe."""
    folio = leer_numero("Folio a buscar: ")
    if folio is None:
        return

    vehiculo = services.buscar_por_folio(vehiculos, int(folio))
    if vehiculo is None:
        print(f"No se encontró ningún vehículo con folio {int(folio)}.\n")
        return

    costo = services.calcular_costo_estancia(vehiculo)
    print(
        f"\nFolio: {vehiculo.folio} | Placa: {vehiculo.placa} | "
        f"Propietario: {vehiculo.propietario} | Horas: {vehiculo.horas} | "
        f"Tarifa/hora: ${vehiculo.tarifa_por_hora:.2f} | Costo: ${costo:.2f}\n"
    )


def actualizar_vehiculo_interactivo(vehiculos: list[VehiculoEstacionado]) -> None:
    """Actualiza un vehículo existente a partir de su folio."""
    folio = leer_numero("Folio del vehículo a actualizar: ")
    if folio is None:
        return

    if services.buscar_por_folio(vehiculos, int(folio)) is None:
        print(f"No se encontró ningún vehículo con folio {int(folio)}.\n")
        return

    print("Deja el campo vacío para no modificarlo.")
    placa = input("Nueva placa: ").strip() or None
    propietario = input("Nuevo propietario: ").strip() or None

    horas_texto = input("Nuevas horas de estancia: ").strip()
    horas = None
    if horas_texto:
        try:
            horas = float(horas_texto)
        except ValueError:
            print("Horas no válidas, no se actualizará ese campo.\n")

    tarifa_texto = input("Nueva tarifa por hora: ").strip()
    tarifa = None
    if tarifa_texto:
        try:
            tarifa = float(tarifa_texto)
        except ValueError:
            print("Tarifa no válida, no se actualizará ese campo.\n")

    try:
        services.actualizar_vehiculo(
            vehiculos,
            int(folio),
            placa=placa,
            propietario=propietario,
            horas=horas,
            tarifa_por_hora=tarifa,
        )
    except ValueError as error:
        print(f"No se pudo actualizar el vehículo: {error}\n")
        return

    print("Vehículo actualizado correctamente.\n")


def eliminar_vehiculo_interactivo(vehiculos: list[VehiculoEstacionado]) -> None:
    """Elimina un vehículo a partir de su folio."""
    folio = leer_numero("Folio del vehículo a eliminar: ")
    if folio is None:
        return

    if services.eliminar_vehiculo(vehiculos, int(folio)):
        print("Vehículo eliminado correctamente.\n")
    else:
        print(f"No se encontró ningún vehículo con folio {int(folio)}.\n")


def mostrar_resumen(vehiculos: list[VehiculoEstacionado]) -> None:
    """Muestra un resumen general del estacionamiento."""
    resumen = services.resumen_general(vehiculos)
    print("\n--- Resumen general ---")
    print(f"Total de vehículos registrados: {resumen['total_vehiculos']}")
    print(f"Ingreso total: ${resumen['ingreso_total']:.2f}")
    print(f"Promedio de horas de estancia: {resumen['promedio_horas']}")
    print(f"Folio con mayor tiempo de estancia: {resumen['vehiculo_mayor_estancia']}\n")


def buscar_por_placa_interactivo(vehiculos: list[VehiculoEstacionado]) -> None:
    """Busca vehículos por placa y los muestra."""
    placa = input("Placa a buscar: ")
    resultados = services.buscar_por_placa(vehiculos, placa)
    if not resultados:
        print(f"No se encontraron vehículos con placa {placa.strip().upper()}.\n")
        return
    for vehiculo in resultados:
        print(f"Folio: {vehiculo.folio} | Propietario: {vehiculo.propietario}")
    print()


def menu() -> None:
    """Ciclo principal del menú del sistema."""
    vehiculos: list[VehiculoEstacionado] = []

    opciones = {
        "1": ("Registrar vehículo", registrar_vehiculo_interactivo),
        "2": ("Mostrar todos los vehículos", listar_vehiculos),
        "3": ("Buscar vehículo por folio", buscar_vehiculo_interactivo),
        "4": ("Actualizar vehículo", actualizar_vehiculo_interactivo),
        "5": ("Eliminar vehículo", eliminar_vehiculo_interactivo),
        "6": ("Buscar vehículos por placa", buscar_por_placa_interactivo),
        "7": ("Mostrar resumen general", mostrar_resumen),
    }

    while True:
        print("===== SISTEMA DE ESTACIONAMIENTO =====")
        for clave, (etiqueta, _) in opciones.items():
            print(f"{clave}. {etiqueta}")
        print("8. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "8":
            print("Saliendo del sistema...")
            break

        accion = opciones.get(opcion)
        if accion is None:
            print("Opción no válida, intente de nuevo.\n")
            continue

        _, funcion = accion
        funcion(vehiculos)


def main() -> None:
    """Función de arranque del programa."""
    menu()


if __name__ == "__main__":
    main()
