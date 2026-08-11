"""Lógica de negocio del sistema de estacionamiento.

Contiene las operaciones de alta, baja, cambio, consulta, validación
y cálculo relacionadas con los vehículos estacionados.
"""

from estacionamiento.models import VehiculoEstacionado


# ---------------------------------------------------------------------
# Validaciones
# ---------------------------------------------------------------------
def validar_placa(placa: str) -> bool:
    """Valida que la placa sea una cadena no vacía."""
    return isinstance(placa, str) and placa.strip() != ""


def validar_propietario(propietario: str) -> bool:
    """Valida que el nombre del propietario sea una cadena no vacía."""
    return isinstance(propietario, str) and propietario.strip() != ""


def validar_horas(horas: float) -> bool:
    """Valida que las horas de estancia sean un número mayor a cero."""
    return isinstance(horas, (int, float)) and not isinstance(horas, bool) and horas > 0


def validar_tarifa(tarifa: float) -> bool:
    """Valida que la tarifa por hora sea un número mayor a cero."""
    return (
        isinstance(tarifa, (int, float)) and not isinstance(tarifa, bool) and tarifa > 0
    )


def validar_folio(folio: int) -> bool:
    """Valida que el folio sea un entero mayor a cero."""
    return isinstance(folio, int) and not isinstance(folio, bool) and folio > 0


def folio_existe(vehiculos: list[VehiculoEstacionado], folio: int) -> bool:
    """Indica si ya existe un registro con el folio proporcionado."""
    return any(vehiculo.folio == folio for vehiculo in vehiculos)


def generar_folio(vehiculos: list[VehiculoEstacionado]) -> int:
    """Genera el siguiente folio disponible a partir de la lista actual."""
    if not vehiculos:
        return 1
    return max(vehiculo.folio for vehiculo in vehiculos) + 1


# ---------------------------------------------------------------------
# Alta / baja / cambio
# ---------------------------------------------------------------------
def registrar_vehiculo(
    vehiculos: list[VehiculoEstacionado],
    folio: int,
    placa: str,
    propietario: str,
    horas: float,
    tarifa_por_hora: float,
) -> VehiculoEstacionado:
    """Registra un nuevo vehículo en la lista de estacionamiento.

    Lanza ValueError si el folio ya existe o si algún dato no es válido.
    """
    if not validar_folio(folio):
        raise ValueError("El folio debe ser un número entero mayor a cero.")
    if folio_existe(vehiculos, folio):
        raise ValueError(f"El folio {folio} ya se encuentra registrado.")
    if not validar_placa(placa):
        raise ValueError("La placa proporcionada no es válida.")
    if not validar_propietario(propietario):
        raise ValueError("El nombre del propietario no es válido.")
    if not validar_horas(horas):
        raise ValueError("Las horas de estancia deben ser un número mayor a cero.")
    if not validar_tarifa(tarifa_por_hora):
        raise ValueError("La tarifa por hora debe ser un número mayor a cero.")

    vehiculo = VehiculoEstacionado(
        folio=folio,
        placa=placa.strip().upper(),
        propietario=propietario.strip(),
        horas=float(horas),
        tarifa_por_hora=float(tarifa_por_hora),
    )
    vehiculos.append(vehiculo)
    return vehiculo


def eliminar_vehiculo(vehiculos: list[VehiculoEstacionado], folio: int) -> bool:
    """Elimina el vehículo con el folio indicado. Devuelve True si lo eliminó."""
    vehiculo = buscar_por_folio(vehiculos, folio)
    if vehiculo is None:
        return False
    vehiculos.remove(vehiculo)
    return True


def actualizar_vehiculo(
    vehiculos: list[VehiculoEstacionado],
    folio: int,
    placa: str | None = None,
    propietario: str | None = None,
    horas: float | None = None,
    tarifa_por_hora: float | None = None,
) -> bool:
    """Actualiza los campos proporcionados de un vehículo existente.

    Solo se modifican los campos que no sean None y que pasen su
    validación correspondiente. Devuelve True si se actualizó algo.
    """
    vehiculo = buscar_por_folio(vehiculos, folio)
    if vehiculo is None:
        return False

    if placa is not None:
        if not validar_placa(placa):
            raise ValueError("La placa proporcionada no es válida.")
        vehiculo.placa = placa.strip().upper()

    if propietario is not None:
        if not validar_propietario(propietario):
            raise ValueError("El nombre del propietario no es válido.")
        vehiculo.propietario = propietario.strip()

    if horas is not None:
        if not validar_horas(horas):
            raise ValueError("Las horas de estancia deben ser un número mayor a cero.")
        vehiculo.horas = float(horas)

    if tarifa_por_hora is not None:
        if not validar_tarifa(tarifa_por_hora):
            raise ValueError("La tarifa por hora debe ser un número mayor a cero.")
        vehiculo.tarifa_por_hora = float(tarifa_por_hora)

    return True


# ---------------------------------------------------------------------
# Consultas / búsquedas
# ---------------------------------------------------------------------
def buscar_por_folio(
    vehiculos: list[VehiculoEstacionado], folio: int
) -> VehiculoEstacionado | None:
    """Busca un vehículo por su folio. Devuelve None si no existe."""
    for vehiculo in vehiculos:
        if vehiculo.folio == folio:
            return vehiculo
    return None


def buscar_por_placa(
    vehiculos: list[VehiculoEstacionado], placa: str
) -> list[VehiculoEstacionado]:
    """Devuelve todos los vehículos que coinciden con la placa dada."""
    placa_normalizada = placa.strip().upper()
    return [v for v in vehiculos if v.placa == placa_normalizada]


# ---------------------------------------------------------------------
# Cálculos / filtros / estadísticas (requeridos por la variante)
# ---------------------------------------------------------------------
def calcular_costo_estancia(vehiculo: VehiculoEstacionado) -> float:
    """Calcula el costo de estancia de un vehículo (horas * tarifa)."""
    return round(vehiculo.horas * vehiculo.tarifa_por_hora, 2)


def calcular_ingreso_total(vehiculos: list[VehiculoEstacionado]) -> float:
    """Calcula el ingreso total generado por todos los vehículos registrados."""
    return round(sum(calcular_costo_estancia(v) for v in vehiculos), 2)


def vehiculo_mayor_tiempo_estancia(
    vehiculos: list[VehiculoEstacionado],
) -> VehiculoEstacionado | None:
    """Encuentra el vehículo con mayor tiempo de estancia (horas).

    Devuelve None si la lista está vacía.
    """
    if not vehiculos:
        return None
    return max(vehiculos, key=lambda v: v.horas)


def calcular_promedio_horas(vehiculos: list[VehiculoEstacionado]) -> float:
    """Calcula el promedio de horas de estancia de todos los vehículos."""
    if not vehiculos:
        return 0.0
    return round(sum(v.horas for v in vehiculos) / len(vehiculos), 2)


def filtrar_por_horas_minimas(
    vehiculos: list[VehiculoEstacionado], horas_minimas: float
) -> list[VehiculoEstacionado]:
    """Filtra los vehículos cuya estancia sea mayor o igual a horas_minimas."""
    return [v for v in vehiculos if v.horas >= horas_minimas]


# ---------------------------------------------------------------------
# Resumen general
# ---------------------------------------------------------------------
def resumen_general(vehiculos: list[VehiculoEstacionado]) -> dict:
    """Genera un resumen general del estado del estacionamiento."""
    mayor_estancia = vehiculo_mayor_tiempo_estancia(vehiculos)
    return {
        "total_vehiculos": len(vehiculos),
        "ingreso_total": calcular_ingreso_total(vehiculos),
        "promedio_horas": calcular_promedio_horas(vehiculos),
        "vehiculo_mayor_estancia": mayor_estancia.folio if mayor_estancia else None,
    }
