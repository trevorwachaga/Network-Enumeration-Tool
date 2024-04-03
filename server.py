import socket
import json
import zlib


def receiveData(s, bufferSize=4096):
    """
    function receives compressed data from client, decompresses it and decodes it
    :param s: socket that data is received from (client)
    :param bufferSize: maximum buffer size
    :return:
    """
    compressedData = b''  # empty bytes object to store compressed data
    while True:
        chunk = s.recv(bufferSize)  # receives data in chunks
        if not chunk:
            break
        if b'END_OF_TRANSMISSION' in chunk:  # if signal found in chunk, it appends all data before the signal
            compressedData += chunk[:chunk.index(b'END_OF_TRANSMISSION')]
            break
        compressedData += chunk  # appends chunk to compressed data

    decodedData = zlib.decompress(compressedData)  # decompresses the received compressed data
    jsonData = decodedData.decode()  # decodes compressed data
    return json.loads(jsonData)


def sendData(cs, data):
    """
    function that converts data to json, encodes it into bytes and sends it
    :param cs: socket where data will be sent
    :param data: encoded data to be sent
    :return:
    """
    jsonData = json.dumps(data)  # converts data to json
    encodedData = jsonData.encode()  # encodes data to bytes
    cs.send(encodedData)  # sends to client


class Server:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        # creation of socket object helped through: https://realpython.com/python-sockets/
        self.controller = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # creates socket object
        self.clients = []  # list stores the client socket info

    def start(self):
        self.controller.bind((self.host, self.port))  # socket binds to the host and port
        self.controller.listen(5)  # listens for connecting, maximum of 5
        print(f"[*] Listening on {self.host}:{self.port}")  # lets user know it's listening

        numClients = int(input("Enter the number of clients to wait for: "))  # user says how many upcoming clients

        for _ in range(numClients):
            client, addr = self.controller.accept()  # accepts connection gets client and address
            client_data = receiveData(client)  # receive data from the client
            clientHostname = client_data.get('hostname', 'Unknown')  # gets the client's hostname from the data sent
            print(f"[*] Accepted connection from {clientHostname}:{addr[1]}")  # prints client's hostname and port
            self.clients.append((client, addr, clientHostname))  # adds client's info to the list

        # closes all client connections
        for clientSocket, _ in self.clients:
            clientSocket.close()


def startController():
    host = '0.0.0.0'  # listens on all available interfaces
    port = 8888       # port to listen on
    server = Server(host, port)
    server.start()  # starts class


if __name__ == "__main__":  # starts the controller if server.py ran
    startController()
