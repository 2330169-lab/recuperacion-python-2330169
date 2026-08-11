# Sistema de Gestión de Estacionamiento

## Datos del estudiante

- **Nombre completo:** Danna Ahylinne Doria Flores
- **Matrícula:** 2330169
- **Grupo:** 8-1
- **Número de variante:** 07 — Estacionamiento

## Nombre del proyecto

`recuperacion-python-2330169` — Sistema de Gestión de Estacionamiento

## Descripción

Programa de consola que administra los vehículos estacionados en un
estacionamiento. Permite registrar el ingreso de un vehículo con su
tiempo de estancia y tarifa por hora, consultar, actualizar y eliminar
registros, así como calcular el costo de cada estancia, el ingreso
total generado y el vehículo con mayor tiempo de estancia, entre otras
estadísticas.

La entidad principal es el **Vehículo estacionado**, identificado por
un **folio** único, con los atributos: placa, propietario, horas de
estancia y tarifa por hora.

## Funcionalidades

1. Registrar un vehículo (genera folio automáticamente y evita folios
   duplicados).
2. Mostrar todos los vehículos registrados.
3. Buscar un vehículo por su folio.
4. Actualizar los datos de un vehículo existente.
5. Eliminar un vehículo.
6. Buscar vehículos por placa.
7. Mostrar un resumen general: total de vehículos, ingreso total,
   promedio de horas de estancia y folio del vehículo con mayor tiempo
   de estancia.

Funciones particulares de la variante (Estacionamiento):

- **Calcular costo de estancia** de un vehículo (`calcular_costo_estancia`).
- **Calcular ingreso total** de todos los vehículos (`calcular_ingreso_total`).
- **Encontrar el vehículo con mayor tiempo de estancia**
  (`vehiculo_mayor_tiempo_estancia`).

El programa valida los datos introducidos (placa, propietario, horas,
tarifa y folio) y continúa funcionando ante entradas incorrectas
razonables, mostrando un mensaje de error sin cerrar la aplicación.

## Estructura del proyecto

```text
recuperacion-python-2330169/
│
├── .gitignore
├── .python-version
├── README.md
├── pyproject.toml
├── uv.lock
│
├── src/
│   └── estacionamiento/
│       ├── __init__.py     # Expone la función main() del paquete
│       ├── main.py         # Menú principal e interacción con el usuario
│       ├── models.py       # Entidad VehiculoEstacionado
│       └── services.py     # Lógica de negocio: altas, bajas, cambios,
│                            # búsquedas, validaciones y cálculos
│
└── tests/
    ├── __init__.py
    └── test_services.py    # Pruebas automatizadas con pytest
```

## Requisitos

- Python 3.12 o superior.
- [`uv`](https://docs.astral.sh/uv/) instalado.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/<usuario>/recuperacion-python-2330169
cd recuperacion-python-2330169
```

## Sincronización

Instalar dependencias y crear el ambiente virtual administrado por `uv`:

```bash
uv sync
```

## Ejecución

```bash
uv run estacionamiento
```

También puede ejecutarse directamente el módulo:

```bash
uv run python -m estacionamiento.main
```

## Pruebas

El proyecto utiliza `pytest`. Para ejecutar las pruebas:

```bash
uv run pytest
```

## Ruff

Revisión de estilo y errores comunes:

```bash
uv run ruff check .
```

Comprobación de formato:

```bash
uv run ruff format --check .
```

## Pruebas implementadas

El archivo `tests/test_services.py` contiene 12 pruebas que verifican:

- **Funcionamiento normal (3):** registrar un vehículo correctamente,
  calcular el costo de una estancia y calcular el ingreso total de
  varios vehículos.
- **Casos límite (2):** buscar el vehículo con mayor tiempo de
  estancia cuando la lista está vacía (debe devolver `None`) y cuando
  hay varios vehículos con distintos tiempos.
- **Datos inválidos (3):** registrar con un folio duplicado, con horas
  negativas y con un folio no válido (cero) deben lanzar `ValueError`.
- **Búsqueda sin resultados (1):** buscar un folio que no existe debe
  devolver `None`.
- **Pruebas adicionales:** eliminar un vehículo, actualizar sus datos
  y generar el resumen general del estacionamiento.

## Decisiones de diseño

- Se separó el proyecto en tres módulos según su responsabilidad:
  `models.py` (entidad de datos), `services.py` (lógica de negocio,
  validaciones y cálculos) y `main.py` (menú e interacción con el
  usuario), de modo que `services.py` pueda probarse de forma
  independiente sin necesidad de simular entradas por teclado.
- La entidad `VehiculoEstacionado` se implementó como `dataclass` para
  mantener el código conciso y con tipado claro.
- El folio se genera automáticamente (`generar_folio`) a partir del
  folio más alto existente, pero `services.py` también valida folios
  proporcionados manualmente para mantener la función reutilizable y
  robusta ante pruebas directas.
- Los datos se almacenan únicamente en memoria, en una lista de
  objetos `VehiculoEstacionado`, como lo permite el alcance del
  examen.
- Las funciones de `services.py` no imprimen nada ni leen del teclado:
  reciben datos y devuelven resultados o lanzan `ValueError`, lo que
  facilita las pruebas automatizadas y separa la lógica de la interfaz
  de consola.

## Problemas encontrados

Durante el desarrollo, la primera versión de `registrar_vehiculo` no
validaba que el folio proporcionado fuera un número entero positivo;
solo se verificaba que no estuviera duplicado. Esto permitía registrar
folios como `0` o negativos si se llamaba a la función directamente
(por ejemplo, desde las pruebas). Se solucionó agregando la función
`validar_folio` y una prueba específica
(`test_registrar_vehiculo_folio_invalido`) que comprueba que se lance
`ValueError` ante un folio no válido.
