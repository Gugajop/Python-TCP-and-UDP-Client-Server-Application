"""
Module for creating loggers for TCP/UDP servers and clients.

Provides factory functions for creationg various loggers used in
an application for working with TCP/UDP protocols. It supports the
creation of both a single main logger and separate loggers for each component.
Each logger has a preset format indicating the source (MAIN/SERVER/CLIENT) and
protocol (TCP/UDP), but all parameters can be redefined.

Example:
    Getting main logger:
        >>> logger = get_main_logger()
        >>> logger.info("Application is running")

    Getting custom logger:
        >>> logger = get_tcp_server_logger(
        ...     level="DEBUG",
        ...     file="custom_tcp.log",
        ...     fromat="%(asctime)s - CUSTOM - %(message)s"
        ... )

    Using universal function:
        >>> logger = get_logger("udp_client", level="WARNING", file="udp.log")
"""


import logging


def get_base_logger(
    name: str,
    level: str,
    format: str = "%(asctime)s - %(levelname)s - %(message)s",
    file: str = "log.txt"
) -> logging.Logger:
    """
    Creates a basic logger with common configuration.

    All other loggers in the module are created based on this basic logger,
    which configures logger with the specified parameters and adds a file
    hander.

    Args:
        name (str): Name logger (used for identification in the logging
            system). It must be unique for each component.
        level (str): Logging level. Acceptable values:
            'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'
        format (str, optional): The format of the log messages. May include
            standard logging attributes: %(asctime)s, %(levelname)s, %(name)s,
            %(message)s, etc.
            Default: "%(asctime)s - %(levelname)s - %(message)s"
        file (str, otional): The path to the file for recording logs. May be
            relative or absolute. By default: "log.txt "

    Returns:
        logging.Logger: Configured logger with a file handler.

    Raises:
        ValueError: If an unsupported logging level is specified.
        PermissionError: If there are no write permissions to the
            specified file.

    Example:
        # Basic usage
        >>> logger = get_base_logger(
        ...     name="myapp",
        ...     level="DEBUG",
        ...     format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        ...     file="/var/log/myapp.log"
        ... )
        >>> logger.debug("Debug message")
    """
    logger = logging.getLogger(name=name)

    logger.setLevel(level)

    formatter = logging.Formatter(
        format,
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler = logging.FileHandler(
        filename=file,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


def get_main_logger() -> logging.Logger:
    """
    Creates a logger for the main script with default settings.

    The logger has a preset format that includes the "MAIN" source.
    By default, it writes to a file 'log.txt ' with the INFO level.

    Returns:
        logging.Logger: The logger for the main script.

    Example:
        >>> log = get_main_logger()
        >>> log.info("Launching app")
        >>> log.warning("Configuration file was not found")
        >>> log.error("Critical error")

    File (default):
        log.txt - the log file

    Format (default):
        %(asctime)s - %(levelname)s - MAIN - %(message)s
        Example: 2024-01-15 10:30:15 - INFO - MAIN - Launching app
    """
    logger = get_base_logger(
        "main",
        "INFO",
        "%(asctime)s - %(levelname)s - MAIN - %(message)s"
    )

    return logger


def get_tcp_server_logger(
    name: str = "tcp_server",
    level: str = "INFO",
    format: str = "%(asctime)s - %(levelname)s - SERVER - TCP - %(message)s",
    file: str = "log.txt"
) -> logging.Logger:
    """
    Creates a custom logger for the TCP server.

    Args:
        name (str, optional): Name of the logger. Default: "tcp_server"
        level (str, optional): Logging level. Default: "INFO"
        format (str, optional): Format of the messages. By default,
            it enables SERVER and TCP
        file (str, optional): File for recording logs. By default: "log.txt "

    Returns:
        logging.Logger: Configured logger for TCP server.

    Example:
        >>> # Use with default settings
        >>> log = get_tcp_server_logger()
        >>> log.info("The server is running on port 8080")
        >>>
        >>> # User Settings
        >>> log = get_tcp_server_logger(
        ...     level="DEBUG",
        ...     file="tcp_server.log",
        ...     format="%(asctime)s - TCP_SERVER - %(levelname)s - %(message)s"
        ... )
        >>> log.debug("The client has connected: 192.168.1.100")

    Format (default):
        %(asctime)s - %(levelname)s - SERVER - TCP - %(message)s
        Example: 2024-01-15 10:30:16 - INFO - SERVER - TCP - Server is running
    """
    logger = get_base_logger(
        name=name,
        level=level,
        format=format,
        file=file
    )

    return logger


def get_tcp_client_logger(
    name: str = "tcp_client",
    level: str = "INFO",
    format: str = "%(asctime)s - %(levelname)s - CLIENT - TCP - %(message)s",
    file: str = "log.txt"
) -> logging.Logger:
    """
    Creates a custom logger for the TCP client.

    Args:
        name (str, optional): Name of the logger. Default: "tcp_client"
        level (str, optional): Logging level. Default: "INFO"
        format (str, optional): Format of the messages. By default,
            it enables CLIENT and TCP
        file (str, optional): File for recording logs. Default: "log.txt"

    Returns:
        logging.Logger: Configured logger for TCP client.

    Example:
        >>> # Use with default settings
        >>> log = get_tcp_client_logger()
        >>> log.info("Connection to the localhost server:8080")
        >>>
        >>> # User settings
        >>> log = get_tcp_client_logger(
        ...     level="DEBUG",
        ...     file="tcp_client.log",
        ...     format="%(asctime)s - %(levelname)s - TCP_CLIENT - %(message)s"
        ... )
        >>> log.debug("Sending a message: Hello")
        >>> log.info("Response received")

    Format (default):
        %(asctime)s - %(levelname)s - CLIENT - TCP - %(message)s
        Пример: 2024-01-15 10:30:17 - INFO - CLIENT - TCP - Connected to server
    """
    logger = get_base_logger(
        name=name,
        level=level,
        format=format,
        file=file
    )

    return logger


def get_udp_server_logger(
    name: str = "udp_server",
    level: str = "INFO",
    format: str = "%(asctime)s - %(levelname)s - SERVER - UDP - %(message)s",
    file: str = "log.txt"
) -> logging.Logger:
    """
    Creates a custom logger for the UDP server.

    Args:
        name (str, optional): Name of the logger. Default: "udp_server"
        level (str, optional): Logging level. Default: "INFO"
        format (str, optional): Format of the messages. By default,
            it enables SERVER and UDP
        file (str, optional): File for recording logs. Default: "log.txt"

    Returns:
        logging.Logger: Configured logger for UDP server.

    Example:
        >>> # Use with default settings
        >>> log = get_udp_server_logger()
        >>> log.info("UDP server is running on port 9090")
        >>>
        >>> # User settings
        >>> log = get_udp_server_logger(
        ...     level="WARNING",
        ...     file="udp_server.log",
        ...     format="%(asctime)s - UDP_SERVER - %(levelname)s - %(message)s"
        ... )
        >>> log.warning("Packet lost from client 192.168.1.100")
        >>> log.error("Error when creating a socket")

    Format (default):
        %(asctime)s - %(levelname)s - SERVER - UDP - %(message)s
        Пример: 2024-01-15 10:30:18 - INFO - SERVER - UDP - UDP server running
    """
    logger = get_base_logger(
        name=name,
        level=level,
        format=format,
        file=file
    )

    return logger


def get_udp_client_logger(
    name: str = "udp_client",
    level: str = "INFO",
    format: str = "%(asctime)s - %(levelname)s - CLIENT - UDP - %(message)s",
    file: str = "log.txt"
) -> logging.Logger:
    """
    Creates a custom logger for the UDP client.

    Args:
        name (str, optional):Name of the logger. Default: "udp_client"
        level (str, optional): Logging level. Default: "INFO"
        format (str, optional): Format of the messages. By default,
            it enables CLIENT and UDP
        file (str, optional): File for recording logs. Default: "log.txt"

    Returns:
        logging.Logger: Configured logger for UDP client.

    Example:
        >>> # Use with default settings
        >>> log = get_udp_client_logger()
        >>> log.info("Sending UDP datagram to localhost:9090")
        >>>
        >>> # User settings
        >>> log = get_udp_client_logger(
        ...     level="DEBUG",
        ...     file="udp_client.log",
        ...     format="%(asctime)s - %(levelname)s - [UDP] - %(message)s"
        ... )
        >>> log.debug("Message: Hello UDP")
        >>> log.info("The message has been sent")

    Format (default):
        %(asctime)s - %(levelname)s - CLIENT - UDP - %(message)s
        Пример: 2024-01-15 10:30:19 - INFO - CLIENT - UDP - Sending message
    """
    logger = get_base_logger(
        name=name,
        level=level,
        format=format,
        file=file
    )

    return logger


# Dictionary for accesing logger creation functions by name
LOGGERS = {
    "main": get_main_logger,
    "tcp_server": get_tcp_server_logger,
    "tcp_client": get_tcp_client_logger,
    "udp_server": get_udp_server_logger,
    "udp_client": get_udp_client_logger
}


def get_logger(name: str, **kwargs) -> logging.Logger:
    """
    A universal function for getting any logger by its name.

    This function provides a single interface for accessing all loggers,
    which makes it easier to use them in other modules. Allows you to transmit
    any parameters for configuring the logger.

    Args:
        name (str): The name of the logger.
            It must be one of the keys of the LOGGERS dictionary.:
            - "main" - main script logger
            - "tcp_server" - TCP server logger
            - "tcp_client" - TCP client logger
            - "udp_server" - UDP server logger
            - "udp_client" - UDP client logger
        **kwargs: Custom named arguments for configuring the logger.
            The available parameters depend on the specific logger:
            - level (str): logging level
            - format (str): message format
            - file (str): file for recording
            - name (str): the name of the logger (overrides the base one)

    Returns:
        logging.Logger: The requested logger with the applied settings.

    Raises:
        ValueError: If the requested logger name is not found in LOGGERS.

    Example:
        >>> # Getting a logger with default settings
        >>> log = get_logger('main')
        >>> log.info("The main script is running")
        >>>
        >>> # Getting a logger with user settings
        >>> log = get_logger(
        ...     'tcp_server',
        ...     level="DEBUG",
        ...     file="custom.log",
        ...     format="%(asctime)s - %(levelname)s - %(message)s"
        ... )
        >>> log.debug("Debug info")
        >>>
        >>> # Getting a UDP client logger with a changed name
        >>> log = get_logger(
        ...     'udp_client',
        ...     name="my_udp_client",
        ...     level="WARNING"
        ... )
        >>>
        >>> # Exception handling
        >>> try:
        ...     log = get_logger('wrong_name')
        ... except ValueError as e:
        ...     print(e)  # Unknown logger: wrong_name.
                            Available: ['main', 'tcp_server', ...]

    Notes:
        This function provides a single interface for accessing all loggers,
        which makes it easier to use them in other modules.
    """
    if name in LOGGERS:
        return LOGGERS[name](**kwargs)
    else:
        raise ValueError(f"Unknown logger: {name}. "
                         f"Available: {list(LOGGERS.keys())}")
