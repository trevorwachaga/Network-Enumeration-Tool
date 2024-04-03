import socket


def startController():
    host = '0.0.0.0'  # listens on all available interfaces
    port = 8888       # port to listen on

    # creation of socket object helped through: https://realpython.com/python-sockets/
    controller = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # creates socket object

    controller.bind((host, port))  # socket binds to the host and port

    controller.listen(5)  # listens for connecting, maximum of 5
    print(f"[*] Listening on {host}:{port}")  # lets user know it's listening

    numClients = int(input("Enter the number of clients to wait for: "))  # user says how many connections are expected

    clients = []  # list stores the client socket info

    # accepts connections from clients
    for _ in range(numClients):
        client, addr = controller.accept()  # accepts connection gets client and address
        print(f"[*] Accepted connection from {addr[0]}:{addr[1]}")  # prints client's IP address and port
        clients.append((client, addr))  # adds client's info to the list


if __name__ == "__main__":  # starts the controller
    startController()
