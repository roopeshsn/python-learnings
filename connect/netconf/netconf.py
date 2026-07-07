import paramiko
import time

# Device information
HOST = "co640"
PORT = 830
USERNAME = "admin"
# PASSWORD = "admin"

# NETCONF Hello message to initiate the session
NETCONF_HELLO = """<?xml version="1.0" encoding="UTF-8"?>
<hello xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <capabilities>
    <capability>urn:ietf:params:netconf:base:1.0</capability>
  </capabilities>
</hello>]]>]]>"""

# NETCONF RPC request to get interface information
NETCONF_GET_INTERFACES = """<?xml version="1.0" encoding="UTF-8"?>
<rpc message-id="101"
     xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <get>
    <filter>
      <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>
    </filter>
  </get>
</rpc>]]>]]>"""

# Establish SSH connection
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(HOST, port=PORT, username=USERNAME, look_for_keys=False)

# Open a new channel for the NETCONF session
channel = ssh.get_transport().open_session()
channel.invoke_subsystem('netconf')

# Send the hello message
channel.send(NETCONF_HELLO)
time.sleep(1)
output = channel.recv(4096).decode('utf-8')
print(f"Server hello: {output}")

# Send the get interfaces RPC request
channel.send(NETCONF_GET_INTERFACES)
time.sleep(2)
output = channel.recv(4096).decode('utf-8')
print(f"Interface information: {output}")

# Close the channel and the SSH connection
channel.close()
ssh.close()