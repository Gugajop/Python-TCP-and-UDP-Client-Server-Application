"""
UDP server for receiving messages from clients and sending responses.

This module implements a UDP server that listens for incoming datagrams,
receives text messages from clients, and sends back responses. It includes
error handling, logging of all operations, and support for command-line
arguments through the common argparser module.

Example:
    Running:
        $ python -m servers.udp_server
            --host 0.0.0.0 --port 8080
"""


import socket
import logging

from utils.argparser import get_parser
from utils.logger import get_logger


def start_server(
    host: str,
    port: int,
    logger: logging.Logger
):
    """
    Starts the UDP server and listens for incoming datagrams.

    The function creates a server socket, binds to the specified address,
    and enters an infinite loop receiving and responding to datagrams.

    Args:
        host (str): IP address to bind the server to.
        port (int): Port to listen on (1-65535).
        logger (logging.Logger): Logger for recording events and errors.

    Example:
        >>> start_server("0.0.0.0", 8080, logger)
    """
    server_socket = None

    try:
        logger.info(f"Creating UDP server socket on {host}:{port}")
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

        server_socket.bind((host, port))
        logger.info(f"Socket bound to {host}:{port}")

        logger.info("=" * 50)
        logger.info("UDP SERVER IS RUNNING")
        logger.info("=" * 50)

        while True:
            try:
                data, client_address = server_socket.recvfrom(4096)

                client_ip, client_port = client_address

                if not data:
                    logger.warning(
                        f"Client {client_ip}:{client_port} sent empty data"
                    )
                else:
                    message_text = data.decode("utf-8")
                    logger.info(
                        f"Received from {client_ip}:{client_port}: "
                        f"{message_text}"
                    )
            except Exception as e:
                logger.error(f"Request error: {e}", exc_info=True)

            response_text = f"Server received: {message_text}"

            try:
                logger.info(
                    f"Sending response to {client_ip}:{client_port}: "
                    f"{response_text}"
                )
                server_socket.sendto(
                    response_text.encode("utf-8"), client_address
                )
            except Exception as e:
                logger.error(
                    f"Failed to send response to {client_ip}:{client_port}: "
                    f"{e}",
                    exc_info=True
                )
    except Exception as e:
        logger.critical(f"Critical server error: {e}", exc_info=True)
    finally:
        if server_socket:
            server_socket.close()
            logger.info("Server socket closed")

        logger.info("=" * 50)
        logger.info("UDP SERVER SHUTDOWN")
        logger.info("=" * 50)


def main():
    """
    Main function of the UDP server.

    Performs the following actions:
    1. Gets a command line argument parser for the UDP server
    2. Parses command line arguments
    3. Configures the logger with default parameters
    4. Checks the correctness of the input parameters
    5. Starts the server with start_server()
    6. Processes the result and possible exceptions
    7. Outputs the final information to the log

    Example:
        >>> if __name__ == "__main__":
        ...     main()

    Command-line arguments (defined in utils.argparser):
        --host : str - Server bind address (required)
        --port : int - Server port (default: 13377)
        --log-level : str - Logging level (DEBUG, INFO, WARNING, ERROR)

    File output:
        ../log_udp-server.txt - file with logs (by default)

    Log format:
        %(asctime)s - %(levelname)s - SERVER - UDP - %(message)s
    """
    parser = get_parser("udp_server")
    args = parser.parse_args()

    logger = get_logger(
        name="udp_server",
        level="INFO",
        file="../log_udp-server.txt"
    )

    logger.info("=" * 50)
    logger.info("STARTING UDP SERVER")
    logger.info("=" * 50)

    try:
        if not args.host:
            logger.error("Server bind address is not specified")

        if args.port < 0 or args.port > 65535:
            logger.error(f"Invalid port: {args.port}. "
                         "Acceptable values: 1-65535")

        else:
            start_server(
                args.host,
                args.port,
                logger
            )
    except Exception as e:
        logger.critical(f"Critical error of main: {e}", exc_info=True)


if __name__ == "__main__":
    main()
