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

        for _ in range(numClients):  # for all connected clients
            client, addr = self.controller.accept()  # accepts connection gets client and address
            client_data = receiveData(client)  # receive data from the client
            clientHostname = client_data.get('hostname', 'Unknown')  # gets the client's hostname from the data sent
            print(f"[*] Accepted connection from {clientHostname}:{addr[1]}")  # prints client's hostname and port
            self.clients.append((client, addr, clientHostname))  # adds client's info to the list

        while True:  # loop used to print out menu that details what the user can do
            print("\nMenu:")
            print("1. Send command to all clients")
            print("2. Send different commands to each clients")
            print("3. Exit")

            choice = input("Choose a number: ")

            if choice.lower() == "1":
                self.sendCommandAll()  # takes user to function that sends to all

            elif choice.lower() == "2":
                pass  # will take user to function that sends different commands to each client

            elif choice.lower() == "3":
                print("\nGoodbye!\n")
                break  # breaks from menu so it can then be closed
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        try:
            for clientSocket, _ in self.clients:  # closes all client connections
                clientSocket.close()
        except ValueError:  # ignores errors that show up in terminal
            pass

    def sendCommandAll(self):
        """
        function allows commands to be sent to all connected clients
        """
        # dictionary mapping used to correspond commands with numbers (easier to navigate)
        commandsMap = {
            1: 'get_users',
            2: 'get_ports',
            3: 'get_procs',
            4: 'get_crons'
        }

        print("Available commands:")  # shows users the commands
        for key, value in commandsMap.items():
            print(f"{key}: {value}")

        choice = int(input("Enter the number corresponding to the command you want to send to all clients: "))
        command = commandsMap.get(choice)  # command that will be sent to clients
        if not command:
            print("Invalid choice. Exiting.")
            return

        # this sends selected command to the clients connected
        for clientSocket, clientAddress, clientHostname in self.clients:
            sendData(clientSocket, {"command": command})  # attached to 'command' so client knows what command
        print("\nCommand sent to all clients.")

        # this receives the data from the client
        for clientSocket, clientAddress, clientHostname in self.clients:
            result = receiveData(clientSocket)
            print(f"\nReceived data from {clientHostname}:")  # user knows which client the data is from
            # client sends data back with name of what it is
            # makes it easy for server to recognise
            if 'userList' in result:
                printUsers(result['userList'])
            elif 'portsList' in result:
                printPorts(result['portsList'])
            elif 'procsList' in result:
                printProcs(result['procsList'])
            elif 'cronsList' in result:
                printCrons(result['cronsList'])


def printUsers(usersData):
    """
    function that displays users
    :param usersData: result of client data, which will contain users
    :return:
    """
    print("\nUser information:")
    for user in usersData:
        print(user)


def printPorts(portsData):
    """
    function that displays port information
    :param portsData: result of client data, which will contain ports
    :return:
    """
    print("\nPort information:")
    print(portsData)


def printProcs(procsData):
    """
    function that displays processes information
    :param procsData: result of client data, which will contain processes
    :return:
    """
    print("\nProcesses information:")
    print(procsData)


def printCrons(cronsData):
    """
    function that prints cronjob information
    :param cronsData: result of client data, which will contain cronjob
    :return:
    """
    print("\nCronjob information")
    print(cronsData)


def startController():
    """
    function provides port that clients can connect to, and then it starts the server
    :return:
    """
    host = '0.0.0.0'  # listens on all available interfaces
    port = 8888       # port to listen on
    server = Server(host, port)
    server.start()  # starts class


if __name__ == "__main__":  # starts the controller if server.py ran
    startController()
