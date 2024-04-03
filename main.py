import threading
import sys


# imports server and client start functions from respective files
from server import startController
from client import startClient


def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <server/client> <ip_address>")  # usage tp run main.py
        sys.exit(1)

    mode = sys.argv[1].lower()  # either server or client
    serverIP = sys.argv[2]  # stores IP from cl in variable

    if mode == 'server':
        serverThread = threading.Thread(target=startController)
        serverThread.start()  # starts the server in a different thread so main can still be used
    elif mode == 'client':
        startClient(serverIP)  # starts the client with provided IP address
    else:
        print("Invalid mode. Please use 'server' or 'client'.")


if __name__ == "__main__":  # starts main function
    main()
