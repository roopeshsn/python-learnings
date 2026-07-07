import requests
from requests.auth import HTTPBasicAuth
import json

requests.packages.urllib3.disable_warnings()

USER = 'admin'
PASS = ''
headers = {'Accept': 'application/yang-data+json'}

api_call = "https://10.80.28.124:6020/restconf/data/openconfig-interfaces:interfaces/interface=Ethernet1%2F1/state"

response = requests.get(api_call, auth=HTTPBasicAuth(USER, PASS), headers=headers, verify=False)
print(response.status_code)

if response.ok:
    data = response.json()
    print(data)