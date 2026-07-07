import requests
from requests.auth import HTTPBasicAuth
import urllib3
import json
from urllib.parse import quote

# Disable SSL certificate warnings (lab only)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

host = "10.80.28.124"
username = "admin"
password = ""

# use %2F for `/`
url = (f"https://{host}:6020/restconf/data/openconfig-interfaces:interfaces")

headers = {
    "Accept": "application/yang-data+json"
}

response = requests.get(
    url,
    auth=HTTPBasicAuth(username, password),
    headers=headers,
    verify=False
)

print(response.status_code)

if response.ok:
    data = response.json()
    print(data)
    with open("response.json", "w") as f:
        json.dump(data, f, indent=4)
    
else:
    print(response.text)
