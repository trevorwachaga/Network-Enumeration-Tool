import subprocess


def windowsPorts():
    """
    function that uses subprocess to open powershell and enter command to get open ports on windows
    """
    result = subprocess.run(["powershell", "Get-NetTCPConnection | Where-Object { $_.State -eq 'Listen' }"], stdout=subprocess.PIPE, text=True, check=True)
    return result.stdout


def windowsUsers():
    """
    function that uses wmi to get users on windows
    """
    import wmi
    list_of_users = []
    w = wmi.WMI()
    for users in w.Win32_UserAccount(["Name"]):  # gets name of user and not additional info
        list_of_users.append(users.Name)  # users added to list for better format
    return list_of_users


def windowsProcesses():
    """
    function gets current running processes on windows
    :return:
    """
    result = subprocess.run(["powershell", "get-process"], stdout=subprocess.PIPE, text=True, check=True)
    return result.stdout


def windowsCronJobs():
    """
    function that gets scheduled tasks on windows
    """
    result = subprocess.run(["schtasks"], stdout=subprocess.PIPE, text=True, check=True)
    return result.stdout
