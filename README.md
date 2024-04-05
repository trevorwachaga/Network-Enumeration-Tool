# Network Enumeration Tool

## Table of Contents
- [Introduction](#introduction)
- [Usage](#usage)
- [How the Tool Works](#how-the-tool-works)
- [Functionality](#functionality)
    - [Server](#server)
    - [Client](#client)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Functions and Methods](#functions-and-methods)


## Introduction
The Network Enumeration Tool is a Python-based tool that allows users to execute commands on client machines from a server. 
From this, the user can retrieve information on the client's users, open ports, running processes and scheduled tasks (Cron jobs). 
It works with multiple clients simultaneously and there is the option to either send the same command to all connected clients, or send different commands to the clients. 

## Usage
To use the Network Enumeration Tool, follow the instructions below:

1. Ensure Python is installed on both the server and client machines.
2. Clone the repository to both the server and client machines.
3. Follow the installation steps outlined in the [Installation](#installation) section.
4. Run the server using `python main.py server` on the server machine.
5. Run the client using `python main.py client <server IP Address>` on each client machine.
6. Follow the prompts on the server terminal to send commands to the clients.

## How the Tool Works
https://github.coventry.ac.uk/storage/user/5749/files/7c4a7b60-c3ee-4790-ad14-9743d2764095

The Network Enumeration Tool consists of two main components: a server and multiple clients.
The server runs and immediately listens, it then asks the user how many clients to wait for.
Then the client can be run, and then it connects to the server. 
Once all clients are connected to the server, a menu appears that asks the user:
1. Send command to all clients
2. Send different commands to specific clients
3. Exit

Within the first menu option, the commands are labelled and associated with numbers, and then the user picks and option. 
Then the data is displayed alongside what the information is and which client it is from. 

Within the second menu option, the commands are labelled and associated with numbers again, however this time it states "Enter the number corresponding to the command you want to send to <Client name>"
It does this for every client, and then after it displays the data, and which client it is from. 


## Functionality
### Server
- The server listens for incoming client connections and accepts commands from the user.
- It can send the same command to all connected clients or different commands to clients. 
- The server displays the results of executed commands received from the clients.

### Client
- The client connects to the server and sends information about the hostname of the machine 
- It listens for commands from the server and executes them.
- The client sends the results of executed commands back to the server.

## Installation
To install the Network Enumeration Tool, follow these steps:

1. Clone the repository to your local machine: `git clone <repository_url>`.
2. Navigate to the project directory: `cd 13058317_IPA2`.
3. Install the required dependencies: `pip install -r requirements.txt`.

## Quick Start
To quickly get started with the Network Enumeration Tool:

1. Follow the installation instructions outlined above.
2. Start the server by running `python main.py server <ip_address>` on the server machine.
3. Start the client on each client machine by running `python main.py client <server_ip>`.

## Functions and Methods
### Server Class <a name="server-class"></a>

#### `start()` <a name="start"></a>

Starts the server and handles client connections.

#### `sendCommandAll()` <a name="sendcommandall"></a>

Sends a command to all connected clients and displays the results.

#### `sendSpecific()` <a name="sendspecific"></a>

Sends different commands to specific clients and displays the results.

### Client Class <a name="client-class"></a>

#### `start()` <a name="start-1"></a>

Connects to the server, receives commands, executes them, and sends back results.
