"""
Module for creating command line argument parsers for TCP/UDP servers
and clients

Provides factory functions for creating various argument parsers used
in an application for working with TCP/UDP protocols. It supports the
creation of both a single main parser and separate parsers for each component.

Example:
    Getting main parser:
        >>> parser = get_main_parser()
        >>> args = parser.args(["tcp", "server", "--host", "0.0.0.0"])

    Getting a separate parser for a TCP server:
        >>> parser = get_tcp_parser()
        >>> args = parser.parse_args(["--host", "0.0.0.0", "--port", "8080"])

    Using universial function:
        >>> parser = get_parser("main")
        >>> args = parser.parse_args(
                ["--host", "127.0.0.1", "--message", "test"]
            )
"""


import argparse


def get_base_parser(
    descriprion: str = None,
    epilog: str = None
) -> argparse.ArgumentParser:
    """
    Creates a basic parser with common formatting.

    All other parsers in the module are created based on this basic parser,
    which ensures uniform formatting of the help.

    Args:
        description (str, optional): Description of parser.
                                     It is displayed at beginning of the help.
        epilog (str, optional): The epilogue of parser.
                                It is displayed at end of the help.

    Returns:
        argparse.ArgumentParser: Configured parser
                                 with RawDescriptionHelpFormatter.

    Example:
        >>> parser = get_base_parser(
        ...     description="My program",
        ...     epilog="Additional information"
        ... )
    """
    parser = argparse.ArgumentParser(
        description=descriprion,
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    return parser


def get_main_parser() -> argparse.ArgumentParser:
    """
    Creates a master parser for managing TCP and UDP clients/servers.

    The main parser has a two-level structure:
    1. Protocol selection (tcp or udp)
    2. Command selection (server or client)

    Returns:
        argparse.ArgumentParser: Configured main parser with
                                 support for subcommands.

    Example:
        >>> parser = get_main_parser()
        >>> # Start TCP server
        >>> args = parser.parse_args(['tcp', 'server', '--host', '0.0.0.0'])
        >>> # Start UDP client
        >>> args = parser.parse_args(['udp', 'client', '--host', '127.0.0.1'])
    """
    parser = get_base_parser(
        descriprion="TCP/UDP clients and servers",
        epilog="""
Usage examples:
    python main.py tcp server --host 0.0.0.0 --port 8080
    python main.py udp client --host 127.0.0.1 --port 9090 --message "Hello"
        """
    )

    subparsers = parser.add_subparsers(
        dest="protocol",
        required=True,
        help="Enter protocol: TCP or UDP"
    )

    # TCP processing section
    tcp_parser = subparsers.add_parser(
        "tcp",
        help="TCP protocol"
    )
    tcp_subparsrers = tcp_parser.add_subparsers(
        dest="command",
        required=True,
        help="TCP commands: server or client"
    )

    get_tcp_server_parser(tcp_subparsrers)
    get_tcp_client_parser(tcp_subparsrers)

    # UDP processing section
    udp_parser = subparsers.add_parser(
        "udp",
        help="UDP protocol"
    )
    udp_subparsers = udp_parser.add_subparsers(
        dest="command",
        required=True,
        help="UDP commands: server or client"
    )

    get_udp_server_parser(udp_subparsers)
    get_udp_client_parser(udp_subparsers)

    return parser


def get_tcp_server_parser(subparsers=None) -> argparse.ArgumentParser:
    """
    Creates a parser for the TCP server.

    It can be used in two ways:
    1. As a separate parser (with subparsers=None) for self-launch
    2. As a subcommand within the main parser (when passing subparsers)

    Args:
        subparsers (argparse._SubParsersAction, optional): A subparser object
            for adding the 'server' command to an existing group.

    Returns:
        argparse.ArgumentParser: Configured parser for TCP server.

    Examples:
        # Separate use
        >>> parser = get_tcp_server_parser()
        >>> args = parser.parse_args(['--host', '0.0.0.0', '--port', '9000'])

        # Use as part of the main parser
        >>> main_parser = argparse.ArgumentParser()
        >>> subparsers = main_parser.add_subparsers()
        >>> get_tcp_server_parser(subparsers)

    Command-line arguments:
        --host : str, required - Host for server
        --port : int, default=8080 - Port for server
    """
    if subparsers is None:
        parser = get_base_parser(
            descriprion="Start TCP server",
            epilog="Example: python tcp_server.py --host 0.0.0.0 --port 8080"
        )
    else:
        parser = subparsers.add_parser(
            "server",
            help="Start TCP server"
        )

    parser.add_argument(
        "--host",
        help="Host for server (required)",
        required=True
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="Port for server (default: 8080)"
    )

    return parser


def get_tcp_client_parser(subparsers=None) -> argparse.ArgumentParser:
    """
    Creates a parser for the TCP client.

    It can be used as a separate parser or as a subcommand.

    Args:
        subparsers (argparse._SubParsersAction, optional): A subparser object
            for adding the 'client' command to an existing group.

    Returns:
        argparse.ArgumentParser: Configured parser for TCP client.

    Example:
        >>> parser = get_tcp_client_parser()
        >>> args = parser.parse_args([
        ...     '--host', 'localhost',
        ...     '--port', '8080',
        ...     '--message', 'Hello'
        ... ])

    Command-line arguments:
        --host : str, required - Server address
        --port : int, default=8080 - Server port
        --message : str, default="Hello TCP!" - Message to send
    """
    if subparsers is None:
        parser = get_base_parser(
            descriprion="Start TCP client",
            epilog="Example: python tcp_client.py --host 0.0.0.0 --port 8080 "
                   "--message Hello"
        )
    else:
        parser = subparsers.add_parser(
            "client",
            help="Start TCP client"
        )

    parser.add_argument(
        "--host",
        help="Server address (required)",
        required=True
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="Server port (default: 8080)"
    )
    parser.add_argument(
        "--message",
        default="Hello TCP!",
        help="Message to send (default: Hello TCP!)"
    )

    return parser


def get_udp_server_parser(subparser=None) -> argparse.ArgumentParser:
    """
    Creates a parser for the UDP server.

    Args:
        subparser (argparse._SubParsersAction, optional): A subparser object
            for adding the 'server' command to an existing group.

    Returns:
        argparse.ArgumentParser: Configured parser for UDP server.

    Example:
        >>> parser = get_udp_server_parser()
        >>> args = parser.parse_args(['--host', '0.0.0.0', '--port', '9090'])

    Command-line arguments:
        --host : str, required - Host for server
        --port : int, default=9090 - Port for server
    """
    if subparser is None:
        parser = get_base_parser(
            descriprion="Start UDP server",
            epilog="Example: python udp_server --host 0.0.0.0 --port 9090"
        )
    else:
        parser = subparser.add_parser(
            "server",
            help="Start UDP server"
        )

    parser.add_argument(
        "--host",
        help="Host for server (required)",
        required=True
    )
    parser.add_argument(
        "--port",
        type=int,
        default=9090,
        help="Port for server (default: 9090)"
    )

    return parser


def get_udp_client_parser(subparsers=None) -> argparse.ArgumentParser:
    """
    Creates a parser for the UDP client.

    Args:
        subparsers (argparse._SubParsersAction, optional): A subparser object
            for adding the 'client' command to an existing group.

    Returns:
        argparse.ArgumentParser: Configured parser for UDP client.

    Example:
        >>> parser = get_udp_client_parser()
        >>> args = parser.parse_args([
        ...     '--host', 'localhost',
        ...     '--port', '9090',
        ...     '--message', 'Hello UDP'
        ... ])

    Command-line arguments:
        --host : str, required - Server address
        --port : int, default=9090 - Server port
        --message : str, default="Hello UDP!" - Message to send
    """
    if subparsers is None:
        parser = get_base_parser(
            descriprion="Start UDP client",
            epilog="Example: python udp_client.py --host 0.0.0.0 --port 9090 "
                   "--message Hello"
        )
    else:
        parser = subparsers.add_parser(
            "client",
            help="Start UDP client"
        )

    parser.add_argument(
        "--host",
        help="Server address (required)",
        required=True
    )
    parser.add_argument(
        "--port",
        type=int,
        default=9090,
        help="Server port (default: 9090)"
    )
    parser.add_argument(
        "--message",
        default="Helli UDP!",
        help="Message to send (default: Hello UDP!)"
    )

    return parser


# Dictionary for accessing parser creation functions by name
PARSERS = {
    "main": get_main_parser,
    "tcp_server": get_tcp_server_parser,
    "tcp_client": get_tcp_client_parser,
    "udp_server": get_udp_server_parser,
    "udp_client": get_udp_client_parser
}


def get_parser(name: str, **kwargs) -> argparse.ArgumentParser:
    """
    A universal function for getting any parser by its name.

    Args:
        name (str): The name of the parser. It must be one of the keys
            of the PARSERS dictionary.:
            - "main" - main parsers
            - "tcp_server" - TCP server parser
            - "tcp_client" - TCP client parser
            - "udp_server" - UDP server parser
            - "udp_client" - UDP client parser
        **kwargs: Additional named arguments passed to
            the parser creation function.
            The available parameters:
            - subparsers (argparse._SubParsersAction): A subparser object
            for adding commands to an existing group.

    Returns:
        argparse.ArgumentParser: The requested argument parser.

    Raises:
        ValueError: If the requested parser name is not found in PARSERS.

    Example:
        >>> # Getting main parser
        >>> main_parser = get_parser('main')
        >>>
        >>> # Getting TCP server parser with additional arguments
        >>> tcp_parser = get_parser('tcp_server', subparsers=my_subparsers)
        >>>
        >>> # Getting separate UDP client parser
        >>> udp_parser = get_parser('udp_client')

    Notes:
        This function provides a single interface for accessing all parsers,
        which makes it easier to use them in other modules.
    """
    if name in PARSERS:
        return PARSERS[name](**kwargs)
    else:
        raise ValueError(f"Unknown parser: {name}. "
                         f"Available: {list(PARSERS.keys())}")
