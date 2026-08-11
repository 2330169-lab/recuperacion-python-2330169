"""Modelos de datos utilizados por el sistema de estacionamiento."""

from dataclasses import dataclass


@dataclass
class VehiculoEstacionado:
    """Representa un vehículo registrado en el estacionamiento.

    Atributos:
        folio: Identificador único del registro.
        placa: Placa del vehículo.
        propietario: Nombre del propietario del vehículo.
        horas: Cantidad de horas que el vehículo permaneció estacionado.
        tarifa_por_hora: Costo cobrado por cada hora de estancia.
    """

    folio: int
    placa: str
    propietario: str
    horas: float
    tarifa_por_hora: float
