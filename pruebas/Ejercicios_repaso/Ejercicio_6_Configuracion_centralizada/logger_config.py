import logging


def configure_logging():

    logger = logging.getLogger()

    logger.setLevel(logging.INFO)

<<<<<<< HEAD
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )
=======
    formatter = logging.Formatter("%(asctime)s - %(level)s - %(name)s - %(message)s")
>>>>>>> 933bc956b03f1cafb5c2ebc03e6bcff632469d3d

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
