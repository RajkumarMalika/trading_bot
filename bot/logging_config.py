import logging
import sys

def setup_logger():
    """Configures logging to write to both a file and the console."""
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.INFO)

    # Format how the logs will look
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    # File Handler (saves to trading_bot.log)
    file_handler = logging.FileHandler("trading_bot.log")
    file_handler.setFormatter(formatter)

    # Console Handler (prints to terminal)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # Add handlers to logger
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger

# Initialize logger to be imported by other modules
logger = setup_logger()