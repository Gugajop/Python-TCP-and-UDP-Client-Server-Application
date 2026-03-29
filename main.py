"""
Main script for running TCP/UDP servers and clients.

This module provides a unified interface for launching any component
of the application: TCP/UDP servers and clients. It parses command-line
arguments, creates appropriate loggers, and delegates execution to the
specific modules.

The script acts as a central dispatcher that:
    1. Parses command-line arguments using the common argparser
    2. Creates loggers for each component using the common logger
    3. Routes execution to the appropriate handler based on
        protocol and command
    4. Manages the overall application flow

Example:
    Running TCP server:
        $ python main.py tcp server --host 0.0.0.0 --port 8080

    Running TCP client:
        $ python main.py tcp client--host localhost --port 8080 --message Hello

    Running UDP server:
        $ python main.py udp server --host 0.0.0.0 --port 9090

    Running UDP client:
        $ python main.py udp client --host localhost --port 9090 --message Hi
"""


from utils.argparser import get_parser
from utils.logger import get_logger


def run_tcp_server(
    args,
    main_logger
):
    """
    Runs the TCP server with the given arguments.

    This function creates a dedicated logger for the TCP server,
    imports the server module dynamically,
    and starts the server with the provided host and port.

    Args:
        args: Parsed command-line arguments containing host and port.
        main_logger: Logger instance for the main script to record events.

    Example:
        >>> run_tcp_server(args, main_logger)
    """
    tcp_server_logger = get_logger("tcp_server")
    main_logger.info("TCP server logger created")

    from servers.tcp_server import start_server

    main_logger.info("Starting TCP server")
    start_server(
        args.host,
        args.port,
        tcp_server_logger
    )


def run_tcp_client(
    args,
    main_logger
):
    """
    Runs the TCP client with the given arguments.

    This function creates a dedicated logger for the TCP client,
    imports the client module dynamically, sends a message to the server,
    and displays the response.

    Args:
        args: Parsed command-line arguments containing host, port, and message.
        main_logger: Logger instance for the main script to record events.

    Example:
        >>> run_tcp_client(args, main_logger)
    """
    tcp_client_logger = get_logger("tcp_client")
    main_logger.info("TCP client logger created")

    from clients.tcp_client import send_message

    main_logger.info("Sending TCP message")
    response = send_message(
        args.host,
        args.port,
        args.message,
        tcp_client_logger
    )

    if response is not None:
        main_logger.info("Message delivered successfully")
        print(f"\nServer response: {response}\n")
    else:
        main_logger.error("Failed to deliver message")


def run_udp_server(
    args,
    main_logger
):
    """
    Runs the UDP server with the given arguments.

    This function creates a dedicated logger for the UDP server,
    imports the server module dynamically, and starts the server
    with the provided host and port.

    Args:
        args: Parsed command-line arguments containing host and port.
        main_logger: Logger instance for the main script to record events.

    Example:
        >>> run_udp_server(args, main_logger)
    """
    udp_server_logger = get_logger("udp_server")
    main_logger.info("UDP server logger created")

    from servers.udp_server import start_server

    main_logger.info("Starting UDP server")
    start_server(
        args.host,
        args.port,
        udp_server_logger
    )


def run_udp_client(
    args,
    main_logger
):
    """
    Runs the UDP client with the given arguments.

    This function creates a dedicated logger for the UDP client,
    imports the client module dynamically, sends a message to the server,
    and displays the response.

    Args:
        args: Parsed command-line arguments containing host, port, and message.
        main_logger: Logger instance for the main script to record events.

    Example:
        >>> run_udp_client(args, main_logger)
    """
    udp_client_logger = get_logger("udp_client")
    main_logger.info("UDP client logger created")

    from clients.udp_client import send_message

    main_logger.info("Sending TCP message")
    response = send_message(
        args.host,
        args.port,
        args.message,
        udp_client_logger
    )

    if response is not None:
        main_logger.info("Message delivered successfully")
        print(f"\nServer response: {response}\n")
    else:
        main_logger.error("Failed to deliver message")


def main():
    """
    Main entry point for the TCP/UDP client-server application.

    This function orchestrates the entire application flow:
    1. Creates the main logger for recording application events
    2. Displays startup banner
    3. Parses command-line arguments using the common argparser
    4. Routes execution to the appropriate handler based on
        protocol and command
    5. Displays shutdown banner when the application terminates

    Example:
        >>> if __name__ == "__main__":
        ...     main()

    Command-line arguments (defined in utils.argparser):
        First level: {tcp, udp} - Protocol selection
        Second level: {server, client} - Component selection
        Component-specific arguments:
            --host : str - Host address (required)
            --port : int - Port number
            --message : str - Message for clients

    Logging:
        - Creates a main logger that writes to the default log file
        - All major events are logged with timestamps and levels
        - Component-specific loggers are created for each subprocess

    File output:
        log.txt - file with main script logs (by default)

    Log format:
        %(asctime)s - %(levelname)s - MAIN - %(message)s
    """
    main_logger = get_logger("main")

    main_logger.info("=" * 50)
    main_logger.info("STARTING TCP/UDP CLIENT-SERVER APPLICATION")
    main_logger.info("=" * 50)

    parser = get_parser("main")
    args = parser.parse_args()

    main_logger.info(f"Command: {args.protocol} {args.command}")

    if args.protocol == "tcp":
        if args.command == "server":
            run_tcp_server(args, main_logger)
        else:
            run_tcp_client(args, main_logger)
    else:
        if args.command == "server":
            run_udp_server(args, main_logger)
        else:
            run_udp_client(args, main_logger)

    main_logger.info("=" * 50)
    main_logger.info("TCP/UDP CLIENT-SERVER APPLICATION STOPPED")
    main_logger.info("=" * 50)


if __name__ == "__main__":
    main()
