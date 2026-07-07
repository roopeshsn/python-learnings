import paramiko

hostname = "10.81.117.76"
username = "admin"
password = ""

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect(
    hostname=hostname,
    username=username,
    password=password
)

stdin, stdout, stderr = ssh.exec_command("show version")

print(stdout.read().decode())
print(stderr.read().decode())

ssh.close()