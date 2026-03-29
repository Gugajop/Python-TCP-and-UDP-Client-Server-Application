"""
TCP client for sending messages to the server and receiving responses.

This module implements a TCP client that connects to the specified server,
sends a text message, and receives a response. It includes error handling,
logging of all operations, and support for command-line arguments through
the common argparser module.

Example:
    Running:
        $ python -m clients.tcp_client
            --host 0.0.0.0 --port 8080 --message Hello
"""


import socket
import logging

from utils.argparser import get_parser
from utils.logger import get_logger


def send_message(
        host: str,
        port: int,
        message: str,
        logger: logging.Logger
) -> str:
    """
    Establishes connection to server, sends message and returns response.

    The function performs a full cycle of interaction with the TCP server:
    1. Connect to the specified host and port
    2. Sending a message
    3. Getting a response
    4. Closing the connection

    Args:
        host (str): IP-address or server domain name.
        port (int): Server port for connection is (1-65535).
        message (str): Text message to send.
        logger (logging.Logger): Logger for recording events and errors.

    Returns:
        str: Response from server is in the form of string, or None in case
            of error. Returns an empty string if the server has not returned
            any data.

    Raises:
        Exceptions are not thrown outside, all errors are
        logged through the logger.

    Example:
        >>> logger = get_logger("tcp_client")
        >>> response = send_message("0.0.0.0", 8080, "Hello", logger)
        >>> if respose:
        ...     print(f"Server replied: {respose}")
    """
    logger.info(f"Connection attempt to {host}:{port}")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        # Connection to server
        try:
            client.connect((host, port))
            logger.info(f"Connected to {host}:{port}")
        except Exception as e:
            logger.error(f"Connection error: {e}", exc_info=True)
            return None

        # Sending message
        try:
            logger.info(f"Sending message: {message}")
            client.send(message.encode("utf-8"))
        except Exception as e:
            logger.error(f"Sending error: {e}", exc_info=True)
            return None

        # Getting a response
        try:
            logger.info("Waiting for a response from the server...")
            response = client.recv(4096)

            if not response:
                logger.warning("The server did not return a response "
                               "(an empty response)")
                return ""

            response_text = response.decode("utf-8")
            logger.info(f"Response received: {response_text}")

            return response_text
        except Exception as e:
            logger.error(f"Error response receiving: {e}", exc_info=True)
            return None


def main():
    """
    Main function of the TCP client.

    Performs the following actions:
    1. Gets a command line argument parser for the TCP client
    2. Parses command line arguments
    3. Configures the logger with default parameters
    4. Checks the correctness of the input parameters
    5. Sends a message via send_message()
    6. Processes the result and possible exceptions
    7. Outputs the final information to the log

    Example:
        >>> if __name__ == "__main__":
        ...     main()

    Command-line arguments (defined in utils.argparser):
        --host : str - Server address (required)
        --port : int - Server port (default: 8080)
        --message : str - Message to send (default: "Hello TCP!")

    File output:
        ../log_tcp-client.txt - file with logs (by default)

    Log format:
        %(asctime)s - %(levelname)s - CLIENT - TCP - %(message)s
    """
    parser = get_parser("tcp_client")
    args = parser.parse_args()

    logger = get_logger(
        name="tcp_client",
        level="INFO",
        file="../log_tcp-client.txt"
    )

    logger.info("=" * 50)
    logger.info("STARTING TCP CLIENT")
    logger.info("=" * 50)

    logger.info(f"Connection parameters: {args.host}:{args.port}")
    logger.info(f"Message: {args.message}")

    try:
        if not args.host:
            logger.error("The connection host is not specified")

        if args.port < 0 or args.port > 65535:
            logger.error(f"Invalid port: {args.port}. "
                         "Acceptable values: 1-65535")

        else:
            response = send_message(
                args.host,
                args.port,
                args.message,
                logger
            )

            if response is not None:
                logger.info("Message delivered")
                logger.info(f"Response: {response}")
            else:
                logger.error("Failed to deliver message")
    except Exception as e:
        logger.critical(f"Critical error: {e}", exc_info=True)
    finally:
        logger.info("=" * 50)
        logger.info("TCP CLIENT SHUTDOWN")
        logger.info("=" * 50)


if __name__ == "__main__":
    main()
