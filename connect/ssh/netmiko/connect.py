from netmiko import ConnectHandler

device = {
    "device_type": "linux",
    "host": "10.81.117.76",
    "username": "root",
    "password": "arastra",
}

connection = ConnectHandler(**device)

output = connection.send_command("show version")

print(output)

connection.disconnect()