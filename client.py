import socket


def startClient(serverAdd):
    port = 8888  # listens on same port as server

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # creates socket for client
    client.connect((serverAdd, port))  # connects to IP address from CL and port
