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
        client_data = receiveData(client)  # receive data from the client
        client_hostname = client_data.get('hostname', 'Unknown')  # gets the client's hostname from the data sent
        print(f"[*] Accepted connection from {client_hostname}:{addr[1]}")  # prints client's hostname and port
        clients.append((client, addr, client_hostname))  # adds client's info to the list


if __name__ == "__main__":  # starts the controller
    startController()
