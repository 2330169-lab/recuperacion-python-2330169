"""Pruebas automatizadas para el módulo services del sistema de estacionamiento."""

import pytest

from estacionamiento import services


def crear_lista_con_un_vehiculo():
    """Función auxiliar: crea una lista con un vehículo ya registrado."""
    vehiculos = []
    services.registrar_vehiculo(vehiculos, 1, "ABC123", "Danna Doria", 3, 15.0)
    return vehiculos


# ---------------------------------------------------------------------
# Casos de funcionamiento normal (3)
# ---------------------------------------------------------------------
def test_registrar_vehiculo_normal():
    vehiculos = []
    vehiculo = services.registrar_vehiculo(
        vehiculos, 1, "abc123", "Danna Doria", 2, 15.0
    )

    assert len(vehiculos) == 1
    assert vehiculo.folio == 1
    assert vehiculo.placa == "ABC123"
    assert vehiculo.propietario == "Danna Doria"


def test_calcular_costo_estancia_normal():
    vehiculos = crear_lista_con_un_vehiculo()
    vehiculo = services.buscar_por_folio(vehiculos, 1)

    costo = services.calcular_costo_estancia(vehiculo)

    assert costo == 45.0  # 3 horas * 15.0


def test_calcular_ingreso_total_normal():
    vehiculos = []
    services.registrar_vehiculo(vehiculos, 1, "AAA111", "Juan Pérez", 2, 10.0)
    services.registrar_vehiculo(vehiculos, 2, "BBB222", "Ana López", 4, 10.0)

    ingreso = services.calcular_ingreso_total(vehiculos)

    assert ingreso == 60.0  # (2 * 10) + (4 * 10)


# ---------------------------------------------------------------------
# Casos límite (2)
# ---------------------------------------------------------------------
def test_vehiculo_mayor_tiempo_estancia_lista_vacia():
    vehiculos = []

    resultado = services.vehiculo_mayor_tiempo_estancia(vehiculos)

    assert resultado is None


def test_vehiculo_mayor_tiempo_estancia_con_varios():
    vehiculos = []
    services.registrar_vehiculo(vehiculos, 1, "AAA111", "Juan Pérez", 2, 10.0)
    services.registrar_vehiculo(vehiculos, 2, "BBB222", "Ana López", 8, 10.0)
    services.registrar_vehiculo(vehiculos, 3, "CCC333", "Luis Ruiz", 5, 10.0)

    resultado = services.vehiculo_mayor_tiempo_estancia(vehiculos)

    assert resultado is not None
    assert resultado.folio == 2
    assert resultado.horas == 8


# ---------------------------------------------------------------------
# Casos de datos incorrectos o inválidos (2)
# ---------------------------------------------------------------------
def test_registrar_vehiculo_folio_duplicado():
    vehiculos = crear_lista_con_un_vehiculo()

    with pytest.raises(ValueError):
        services.registrar_vehiculo(vehiculos, 1, "XYZ999", "Otro Dueño", 1, 15.0)


def test_registrar_vehiculo_horas_negativas():
    vehiculos = []

    with pytest.raises(ValueError):
        services.registrar_vehiculo(vehiculos, 1, "ABC123", "Danna Doria", -3, 15.0)


def test_registrar_vehiculo_folio_invalido():
    vehiculos = []

    with pytest.raises(ValueError):
        services.registrar_vehiculo(vehiculos, 0, "ABC123", "Danna Doria", 3, 15.0)


# ---------------------------------------------------------------------
# Búsqueda sin resultados (1)
# ---------------------------------------------------------------------
def test_buscar_por_folio_inexistente():
    vehiculos = crear_lista_con_un_vehiculo()

    resultado = services.buscar_por_folio(vehiculos, 999)

    assert resultado is None


# ---------------------------------------------------------------------
# Pruebas adicionales sobre el resto de las operaciones
# ---------------------------------------------------------------------
def test_eliminar_vehiculo_existente():
    vehiculos = crear_lista_con_un_vehiculo()

    eliminado = services.eliminar_vehiculo(vehiculos, 1)

    assert eliminado is True
    assert services.buscar_por_folio(vehiculos, 1) is None


def test_actualizar_vehiculo_existente():
    vehiculos = crear_lista_con_un_vehiculo()

    actualizado = services.actualizar_vehiculo(vehiculos, 1, horas=5)

    assert actualizado is True
    vehiculo = services.buscar_por_folio(vehiculos, 1)
    assert vehiculo.horas == 5


def test_resumen_general():
    vehiculos = []
    services.registrar_vehiculo(vehiculos, 1, "AAA111", "Juan Pérez", 2, 10.0)
    services.registrar_vehiculo(vehiculos, 2, "BBB222", "Ana López", 4, 10.0)

    resumen = services.resumen_general(vehiculos)

    assert resumen["total_vehiculos"] == 2
    assert resumen["ingreso_total"] == 60.0
    assert resumen["vehiculo_mayor_estancia"] == 2
