import socket
import json
import zlib
from functionsFile.printingResults import printUsers, printPorts, printProcs, printCrons  # imports file that prints data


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


def saveData(data, dataType, clientName):
    """
    function that saves data from client into a file
    :param data: data from client machine
    :param dataType: either users, ports, processes or cronjob
    :param clientName: name of connected client
    :return:
    """
    outputDir = "clientOutput"
    filename = f"{outputDir}/{clientName}_{dataType}_data.txt"  # saved under client name and data type
    with open(filename, 'w') as f:  # uses write as it rewrites previous data
        if isinstance(data, list):  # used so users can be saved into file
            formatted_data = "\n".join(data)
        else:
            formatted_data = str(data)
        f.write(formatted_data)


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
        print(f"[*] Server IP address: {socket.gethostbyname(socket.gethostname())}")  # states IP of server machine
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
                self.sendDifferent()  # will take user to function that sends different commands to each client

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
        method allows commands to be sent to all connected clients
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

        choice = None
        while choice not in commandsMap:
            choice = int(input("Enter the number corresponding to the command you want to send to all clients: "))
            try:
                choice = int(choice)
            except ValueError:
                print("Invalid Choice, try again")

        command = commandsMap.get(choice)  # command that will be sent to clients

        # this sends selected command to the clients connected
        for clientSocket, clientAddress, clientHostname in self.clients:
            sendData(clientSocket, {"command": command})  # attached to 'command' so client knows what command
        print("\nCommand sent to all clients.")

        self.displayClientResults()  # calls method that displays from client

    def sendDifferent(self):
        """
        method to send different commands to each connected client
        :return:
        """
        commandsMap = {
            1: 'get_users',
            2: 'get_ports',
            3: 'get_procs',
            4: 'get_crons'
        }

        # iterates over each connected client, uses enumerate to keep track of the index of each client and its data
        for index, (clientSocket, clientAddress, clientHostname) in enumerate(self.clients, 1):
            print(f"\nClient {index}: {clientHostname}")
            print("Available commands:")
            for key, value in commandsMap.items():
                print(f"{key}: {value}")

            choice = None
            while choice not in commandsMap:
                # user must input valid number before the code continues
                choice = int(input(f"Enter the number corresponding to the command you want to send to {clientHostname}: "))
            try:
                choice = int(choice)
                if choice in commandsMap:
                    command = commandsMap.get(choice)
                    sendData(clientSocket, {"command": command})
                    print(f"Command '{command}' sent to {clientHostname}.")
                else:
                    print("Invalid choice. Please enter a valid number.")
            except ValueError:
                print("Invalid choice. Please enter a valid number.")

        print("\nCommands sent to all clients.")
        self.displayClientResults()  # calls method that displays results from client

    def displayClientResults(self):
        """
        method to display results of command, used so code is not repeated
        """
        for clientSocket, clientAddress, clientHostname in self.clients:
            result = receiveData(clientSocket)  # receives data from client
            print(f"\nReceived data from {clientHostname}:")
            # conditional statements that identifies 'name' of data and then displays the result
            if 'userList' in result:
                printUsers(result['userList'])
                saveData((result['userList']), 'user', clientHostname)
            elif 'portsList' in result:
                printPorts(result['portsList'])
                saveData((result['portsList']), 'ports', clientHostname)
            elif 'procsList' in result:
                printProcs(result['procsList'])
                saveData((result['procsList']), 'processes', clientHostname)
            elif 'cronsList' in result:
                printCrons(result['cronsList'])
                saveData((result['cronsList']), 'cronjob', clientHostname)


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
