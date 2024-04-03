import socket
import json
import zlib


def sendData(s, data):
    """
    function that converts data to json, compresses it using zlib and sends it through socket
    :param s: where data will be sent to
    :param data: the compressed data to be sent
    :return:
    """
    jsonData = json.dumps(data)  # converts data to json string
    encodedData = jsonData.encode()  # json string turns into bytes
    compressedData = zlib.compress(encodedData)  # compresses data using zlib
    s.sendall(compressedData)  # sendall ensures all compressed data is sent
    s.send(b'END_OF_TRANSMISSION')  # send end-of-transmission signal to tell server all data has been sent


def receiveData(s, bufferSize=4096):
    """
    function that receives data from server socket and decodes it
    :param s: server socket where data is received from
    :param bufferSize: maximum size of data to be received
    :return:
    """
    data = s.recv(bufferSize)  # receives data from socket
    decodedData = json.loads(data)  # decodes the data
    return decodedData


def startClient(serverAdd):
    port = 8888  # listens on same port as server

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # creates socket for client
    clientHostname = socket.gethostname()  # gets hostname of client
    client.connect((serverAdd, port))  # connects to IP address from CL and port

    sendData(client, {"hostname": clientHostname})  # sends hostname to server
