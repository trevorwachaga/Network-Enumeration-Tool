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