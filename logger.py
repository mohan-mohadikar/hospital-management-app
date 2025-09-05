from loguru import logger


def setup_logging(app):
    """Configure logging for the Flask app and intercept logs.

    This sets a basic logger that writes to stdout.
    """
    # Example: configure loguru formatting and attach to Flask
    logger.remove()
    logger.add(lambda msg: print(msg, end=""), level="INFO")

    # attach to app for easy access
    app.logger = logger
