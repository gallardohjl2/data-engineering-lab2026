"""
Dejamos el print y comenzamos con loggin

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")

logging.info("Programa iniciado")
logging.warning("Esto es una advertencia")
logging.error("Ocurrió un error")


DEBUG
INFO
WARNING
ERROR
CRITICAL

"""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")

logging.debug("Mensaje de debug")
logging.info("Programa iniciado")
logging.warning("Esto es una advertencia")
logging.error("Ocurrió un error")
