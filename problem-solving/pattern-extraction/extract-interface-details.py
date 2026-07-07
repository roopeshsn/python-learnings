import re

interfaces_input = """
roopesh@roopeshsn.com:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host noprefixroute
       valid_lft forever preferred_lft forever
2: ens3: <BROADCAST,MULTICAST,UP,LOWER_UP> 
    link/ether fa:16:3e:dd:b6:f1 brd ff:ff:ff:ff:ff:ff
    altname enp0s3
    inet 10.145.43.31/19 metric 100 brd 10.145.63.255 scope global dynamic ens3
       valid_lft 69782sec preferred_lft 69782sec
    inet6 2620:128:e008:4806::265/64 scope global
       valid_lft forever preferred_lft forever
    inet6 fe80::f816:3eff:fedd:b6f6/64 scope link
       valid_lft forever preferred_lft forever
4: docker0: <NO-CARRIER,BROADCAST,MULTICAST,UP> mtu 1500 qdisc noqueue state DOWN group default
    link/ether 02:42:2b:88:45:61 brd ff:ff:ff:ff:ff:ff
    inet 10.10.0.5/24 brd 10.10.0.255 scope global
"""

ips = re.findall(r'(\d+\.\d+\.\d+\.\d+)\/(\d+)', interfaces_input)
print(ips)

current_interface = None
interfaces = {}

for line in interfaces_input.splitlines():
    match = re.match(r'^\d+:\s+([^:]+):', line)
    if match:
        current_interface = match.group(1)
        interfaces[current_interface] = []
        continue
    
    match = re.search(r'inet\s+(\d+\.\d+\.\d+\.\d+)/(\d+)', line)
    if match and current_interface:
        ip = match.group(1)
        prefix = match.group(2)

        interfaces[current_interface].append({
            "ip": ip,
            "prefix": prefix
        })

print(interfaces)

# Alternative approach
blocks = re.split(
    r'(?=^\d+:\s+[^:]+:)',
    interfaces_input,
    flags=re.MULTILINE
)

for block in blocks:
    print(block)


# It's better of instead of getting output using the command `ip a` we can run `ip addr show -j`