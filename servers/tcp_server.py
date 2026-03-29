"""
TCP server for receiving messages from clients and sending responses.

This module implements a TCP server that listens for incoming connections,
receives text messages from clients, and sends back responses. It includes
multithreading support for handling multiple clients simultaneously, error
handling, logging of all operations, and support for command-line arguments
through the common argparser module.

Example:
    Running:
        $ python -m servers.tcp_server
            --host 0.0.0.0 --port 8080
"""


import socket
import threading
import logging

from utils.argparser import get_parser
from utils.logger import get_logger


def handle_client(
    client_socket: socket.socket,
    client_address: tuple,
    logger: logging.Logger
):
    """
    Handles communication with a single connected client.

    The function processes one client connection in a separate thread:
    1. Receives a message from the client
    2. Logs the received message
    3. Sends a response back to the client
    4. Closes the connection

    Args:
        client_socket (socket.socket): Socket object for client communication.
        client_address (tuple): Client's address (IP, port) as (host, port).
        logger (logging.Logger): Logger for recording events and errors.

    Example:
        >>> handle_client(client_sock, ('127.0.0.1', 54321), logger)
    """
    client_ip, client_port = client_address
    logger.info(f"New connection from {client_ip}:{client_port}")

    with client_socket as sock:
        try:
            logger.info(f"Waiting for data from {client_ip}:{client_port}")
            request_data = sock.recv(4096)

            if not request_data:
                logger.warning(
                    f"Client {client_ip}:{client_port} sent empty data"
                )
                return

            request_text = request_data.decode("utf-8")
            logger.info(
                f"Received from {client_ip}:{client_port}: {request_text}"
            )
        except Exception as e:
            logger.error(f"Request error: {e}", exc_info=True)
            return

        response_text = f"Server received: {request_text}"

        try:
            logger.info(
                f"Sending response to {client_ip}:{client_port}: "
                f"{response_text}"
            )
            sock.send(response_text.encode("utf-8"))
        except Exception as e:
            logger.error(
                f"Failed to send response to {client_ip}:{client_port}: {e}",
                exc_info=True
            )
            return

        logger.info(
            f"Request from {client_ip}:{client_port} processed successfully"
        )

    logger.info(f"Connection to {client_ip}:{client_port} closed")


def start_server(
    host: str,
    port: int,
    logger: logging.Logger
):
    """
    Starts the TCP server and listens for incoming connections.

    The function creates a server socket, binds to the specified address,
    and enters an infinite loop accepting client connections. Each client
    is handled in a separate thread.

    Args:
        host (str): IP address to bind the server to.
        port (int): Port to listen on (1-65535).
        logger (logging.Logger): Logger for recording events and errors.
    Example:
        >>> start_server("0.0.0.0", 8080, logger)
    """
    server_socket = None

    try:
        logger.info(f"Creating TCP server socket on {host}:{port}")
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        server_socket.bind((host, port))
        logger.info(f"Socket bound to {host}:{port}")

        server_socket.listen(5)
        logger.info(f"Server listening on {host}:{port}")

        logger.info("=" * 50)
        logger.info("TCP SERVER IS RUNNING")
        logger.info("=" * 50)

        while True:
            try:
                client_socket, client_address = server_socket.accept()

                client_handler = threading.Thread(
                    target=handle_client,
                    args=(client_socket, client_address, logger)
                )
                client_handler.start()
            except Exception as e:
                logger.error(f"Error accepting connection: {e}", exc_info=True)
                continue
    except Exception as e:
        logger.critical(f"Critical server error: {e}", exc_info=True)
    finally:
        if server_socket:
            server_socket.close()
            logger.info("Server socket closed")

        logger.info("=" * 50)
        logger.info("TCP SERVER SHUTDOWN")
        logger.info("=" * 50)


def main():
    """
    Main function of the TCP server.

    Performs the following actions:
    1. Gets a command line argument parser for the TCP server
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
        --port : int - Server port (default: 8080)
        --log-level : str - Logging level (DEBUG, INFO, WARNING, ERROR)

    File output:
        ../log_tcp-server.txt - file with logs (by default)

    Log format:
        %(asctime)s - %(levelname)s - SERVER - TCP - %(message)s
    """
    parser = get_parser("tcp_server")
    args = parser.parse_args()

    logger = get_logger(
        name="tcp_server",
        level="INFO",
        file="../log_tcp-server.txt"
    )

    logger.info("=" * 50)
    logger.info("STARTING TCP SERVER")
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
