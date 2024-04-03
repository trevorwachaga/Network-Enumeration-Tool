import socket
import json
import zlib
import platform
import sys
from linuxFunctions import linuxUsers, linuxPorts, linuxProcesses, linuxCronJobs
from windowsFunctions import windowsUsers, windowsPorts, windowsProcesses, windowsCronJobs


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


class Client:
    def __init__(self, serverAddress, port):
        self.serverAddress = serverAddress
        self.port = port
        self.osPlatform = platform.system()
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # creation of socket
        self.clientHostname = socket.gethostname()  # gets hostname of client

    def start(self):
        self.client.connect((self.serverAddress, self.port))  # connects to IP from CL and port
        self.sendData({"hostname": self.clientHostname})  # sends hostname to server

    def sendData(self, data):
        """
        function that converts data to json, compresses it using zlib and sends it through socket
        :param self: where data will be sent to
        :param data: the compressed data to be sent
        :return:
        """
        jsonData = json.dumps(data)  # converts data to json string
        encodedData = jsonData.encode()  # json string turns into bytes
        compressedData = zlib.compress(encodedData)  # compresses data using zlib
        self.client.sendall(compressedData)  # sendall ensures all compressed data is sent
        self.client.send(b'END_OF_TRANSMISSION')  # send signal to tell server all data has been sent


def startClient(serverAdd):
    """
    function that connects to server. Function used when client.py ran
    :param serverAdd: IP address of server. From command line
    """
    port = 8888  # listens on same port as server
    client = Client(serverAdd, port)
    client.start()  # starts client class


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python client.py <server_ip>")
        sys.exit(1)

    serverIp = sys.argv[1]  # gets IP from command line argument
    startClient(serverIp)  # starts client with provided IP
