import subprocess


def linuxPorts():
    """
    function that uses subprocess to get open ports on linux
    :return:
    """
    result = subprocess.run(["ss", "-tulpn"], stdout=subprocess.PIPE, text=True, check=True)
    return result.stdout


def linuxUsers():
    """
    function that gets users on linux and not additional info
    :return:
    """
    result = subprocess.run(['getent', 'passwd'], stdout=subprocess.PIPE, text=True, check=True)
    usernames = [line.split(':')[0] for line in result.stdout.splitlines()]  # used to get name of user only
    return usernames


def linuxProcesses():
    """
    function gets running processes on linx
    """
    result = subprocess.run(["ps", "aux"], stdout=subprocess.PIPE, text=True, check=True)
    return result.stdout


def linuxCronJobs():
    """
    function that gets crontab jobs on linux
    """
    result = subprocess.run(["cat", "/etc/crontab"], stdout=subprocess.PIPE, text=True, check=True)
    return result.stdout
