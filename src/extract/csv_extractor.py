"""
Extractor Genérico de Archivos CSV (Comma Separated Values)

Responsabilidades:

1. Verificar que el archivo exista.
2. Abrirlo.
3. Leer encabezados.
4. Validad el contrato.
5. Leer registros.
6. Regresar list[dict]

No realiza todavia:

- Conversión de Tipos.
- Validación de Fechas.
- Tratamiento de nulos.
- Reglas del negocio.
- Eliminación de duplicados.
"""

import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

# Importamos el path porque el extractor no construye la ruta del proyecto, pero si recibe un objeto Path

# ========================= Función que valida la existencia de un arhivo y que lo sea =========================#


def validate_file(file_path: Path) -> None:
    """
    Valida que la ruta exista y sea un archivo.
    """

    # file path -> Está en el paquete pathlib y verifica si el archivo existe
    if not file_path.exists():
        raise FileNotFoundError(f"No existe el archivo: {file_path}")

    # is_file() -> Está en el paquete pathlib y verifica que el csv sea un archivo
    if not file_path.is_file():
        raise ValueError(f"La ruta no corresponde a un archivo: {file_path}")
    # raise -> Genera una excepción y detiene el flujo normal

    # ========================= Función que valida las columnas =========================#


def validate_columns(actual_columns: list[str], required_columns: list[str]) -> None:
    """
    Valida estrictamente la estructura del archivo
    """

    actual_set = set(actual_columns)
    required_set = set(required_columns)

    missing_columns = required_set - actual_set

    seen_columns: set[str] = set()
    duplicated_columns: set[str] = set()

    for column in actual_columns:
        if column in seen_columns:
            duplicated_columns.add(column)
        else:
            seen_columns.add(column)

    if missing_columns or duplicated_columns:
        message = "El archivo no cumple con el contrato estructural"

        if missing_columns:
            message += f"\nColumnas faltantes: {sorted(missing_columns)}"

        if duplicated_columns:
            message += f"\nColumnas duplicadas: {sorted(duplicated_columns)}"

        raise ValueError(message)


def extract_csv(
    file_path: Path,
    required_columns: list[str],
) -> list[dict[str, str]]:
    """
    Extrae registros después de validar la estructura del CSV.
    """

    logger.info("Iniciando extracción del archivo: %s", file_path.name)

    validate_file(file_path)

    logger.info("Archivo localizado correctamente: %s", file_path)

    with open(
        file_path,
        mode="r",
        encoding="utf-8-sig",
        newline="",
    ) as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames is None:
            raise ValueError("El archivo CSV no contiene encabezados.")

        actual_columns: list[str] = []

        for column in reader.fieldnames:
            actual_columns.append(column.strip())

        validate_columns(actual_columns, required_columns)

        reader.fieldnames = actual_columns

        logger.info(
            "Contrato estructural validado correctamente:",
        )

        records = []

        for row_number, record in enumerate(reader, start=2):
            if None in record:
                raise ValueError(
                    f"Fila {row_number}: contiene mas campos que el encabezado"
                )

            if any(value is None for value in record.values()):
                raise ValueError(
                    f"Fila {row_number}: contiene menos campos que el encabezado"
                )

            record["source_row_number"] = row_number
            records.append(record)

        logger.info("Registros extraidos: %s", len(records))

        return records
