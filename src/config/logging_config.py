"""
Configuración centralizada del logging del proyecto.
"""

import logging


def setup_logging() -> None:
    """
    Configura el sistema de logging de la aplicación.

    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
