# Modules
from pygnmi.client import gNMIclient
import json

# Variables
host = ('10.81.117.76', '6030')

# Body
if __name__ == '__main__':
    with gNMIclient(target=host, username='admin', password='', insecure=True) as gc:
         result = gc.get(path=['openconfig:interfaces'])
    print(json.dumps(result, indent=4))