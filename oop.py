class Device:
    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip

    def connect(self):
        print(f"Connecting to {self.hostname} ...")

switch1 = Device("switch1", "192.168.1.1")
switch2 = Device("switch2", "192.168.1.2")

print(switch1.hostname)
print(switch2.hostname)