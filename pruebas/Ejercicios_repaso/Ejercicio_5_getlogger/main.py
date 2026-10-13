import logging

from extractor import extraer_datos

logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(name)s - %(message)s")

logger = logging.getLogger(__name__)


def main():
    logger.info("Iniciando programa")

    datos = extraer_datos()

    logger.info("se recibieron %d registros", len(datos))


if __name__ == "__main__":
    main()
