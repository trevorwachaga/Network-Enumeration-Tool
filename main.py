import threading
import sys


# imports server and client start functions from respective files
from server import Server
from client import Client


def main():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python main.py <server/client> [<ip_address> for client mode]")
        sys.exit()

    mode = sys.argv[1].lower()  # either server or client

    if mode == 'server':
        serverThread = threading.Thread(target=startServer)
        serverThread.start()  # starts the server in a different thread so main can still be used
    elif mode == 'client':
        if len(sys.argv) != 3:
            print("Usage: python main.py client <ip_address>")
            sys.exit()
        else:
            serverIP = sys.argv[2]  # stores IP from cl in variable
            startClient(serverIP)  # starts the client with provided IP address
    else:
        print("Invalid mode. Please use 'server' or 'client'.")


def startServer():
    """
    function that starts server in server.py
    """
    host = '0.0.0.0'
    port = 8888
    server = Server(host, port)
    server.start()


def startClient(serverAddress):
    """
    function that starts client in client.py
    :param serverAddress: IP address that will be used to connect to
    :return:
    """
    client = Client(serverAddress, port=8888)
    client.start()


if __name__ == "__main__":  # starts main function
    main()
