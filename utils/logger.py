import logging
import os
import sys


class Logger:
    @staticmethod
    def get_logger(name):
        """Returns a logger instance that logs to both file and console.

        The log directory is created inside the project (one level above the utils package),
        ensuring the logs are placed under <project_root>/logs.
        """

        # Determine project root based on this file's location and place logs in <project_root>/logs
        utilities_dir = os.path.dirname(__file__)
        project_root = os.path.abspath(os.path.join(utilities_dir, os.pardir))
        log_directory = os.path.join(project_root, "logs")
        log_file = os.path.join(log_directory, "test_log.log")

        # Create logs directory if it doesn't exist
        if not os.path.exists(log_directory):
            os.makedirs(log_directory, exist_ok=True)

        # Configure logger
        logger = logging.getLogger(name)
        logger.setLevel(logging.DEBUG)  # Capture all log levels

        # Remove duplicate handlers if already added
        if logger.hasHandlers():
            logger.handlers.clear()

        # File handler: append to the file to preserve logs across runs
        file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
        file_handler.setFormatter(
            logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        )
        file_handler.setLevel(logging.DEBUG)

        # Console handler: Logs to the terminal using sys.stdout
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(
            logging.Formatter('%(levelname)s - %(message)s')
        )
        console_handler.setLevel(logging.DEBUG)

        # Add handlers to the logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        # Prevent log propagation
        logger.propagate = False

        return logger