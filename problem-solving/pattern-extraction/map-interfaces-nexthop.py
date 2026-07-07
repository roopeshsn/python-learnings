import re

interfaces_output = """
roopesh@roopesC3R9D5m ~ % ifconfig
lo0: flags=8049<UP,LOOPBACK,RUNNING,MULTICAST> mtu 16384
	options=1203<RXCSUM,TXCSUM,TXSTATUS,SW_TIMESTAMP>
	inet 127.0.0.1 netmask 0xff000000
	inet6 ::1 prefixlen 128
	inet6 fe80::1%lo0 prefixlen 64 scopeid 0x1
	inet 10.0.0.1 netmask 0xff000000
	inet 10.0.0.2 netmask 0xff000000
	nd6 options=201<PERFORMNUD,DAD>
gif0: flags=8010<POINTOPOINT,MULTICAST> mtu 1280
stf0: flags=0<> mtu 1280
anpi0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 5e:09:1e:57:04:b0
	media: none
	status: inactive
anpi2: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 5e:09:1e:57:04:b2
	media: none
	status: inactive
anpi1: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 5e:09:1e:57:04:b1
	media: none
	status: inactive
en4: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 5e:09:1e:57:04:90
	nd6 options=201<PERFORMNUD,DAD>
	media: none
	status: inactive
en5: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 5e:09:1e:57:04:91
	nd6 options=201<PERFORMNUD,DAD>
	media: none
	status: inactive
en7: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 5e:09:1e:57:04:92
	nd6 options=201<PERFORMNUD,DAD>
	media: none
	status: inactive
en1: flags=8963<UP,BROADCAST,SMART,RUNNING,PROMISC,SIMPLEX,MULTICAST> mtu 1500
	options=460<TSO4,TSO6,CHANNEL_IO>
	ether 36:d0:cf:6c:31:c0
	media: autoselect <full-duplex>
	status: inactive
en2: flags=8963<UP,BROADCAST,SMART,RUNNING,PROMISC,SIMPLEX,MULTICAST> mtu 1500
	options=460<TSO4,TSO6,CHANNEL_IO>
	ether 36:d0:cf:6c:31:c4
	media: autoselect <full-duplex>
	status: inactive
en3: flags=8963<UP,BROADCAST,SMART,RUNNING,PROMISC,SIMPLEX,MULTICAST> mtu 1500
	options=460<TSO4,TSO6,CHANNEL_IO>
	ether 36:d0:cf:6c:31:c8
	media: autoselect <full-duplex>
	status: inactive
bridge0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=63<RXCSUM,TXCSUM,TSO4,TSO6>
	ether 36:d0:cf:6c:31:c0
	Configuration:
		id 0:0:0:0:0:0 priority 0 hellotime 0 fwddelay 0
		maxage 0 holdcnt 0 proto stp maxaddr 100 timeout 1200
		root id 0:0:0:0:0:0 priority 0 ifcost 0 port 0
		ipfilter disabled flags 0x0
	member: en1 flags=3<LEARNING,DISCOVER>
	        ifmaxaddr 0 port 10 priority 0 path cost 0
	member: en2 flags=3<LEARNING,DISCOVER>
	        ifmaxaddr 0 port 11 priority 0 path cost 0
	member: en3 flags=3<LEARNING,DISCOVER>
	        ifmaxaddr 0 port 12 priority 0 path cost 0
	nd6 options=201<PERFORMNUD,DAD>
	media: <unknown type>
	status: inactive
ap1: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=6460<TSO4,TSO6,CHANNEL_IO,PARTIAL_CSUM,ZEROINVERT_CSUM>
	ether 9a:74:b2:ff:32:71
	nd6 options=201<PERFORMNUD,DAD>
	media: autoselect (none)
	status: inactive
en0: flags=8963<UP,BROADCAST,SMART,RUNNING,PROMISC,SIMPLEX,MULTICAST> mtu 1500
	options=6460<TSO4,TSO6,CHANNEL_IO,PARTIAL_CSUM,ZEROINVERT_CSUM>
	ether 8a:cd:27:87:a4:31
	inet6 fe80::186f:c592:11f2:d55c%en0 prefixlen 64 secured scopeid 0xe
	inet6 2406:7400:c6:b10a:1c86:f6af:4239:8f00 prefixlen 64 autoconf secured
	inet6 2406:7400:c6:b10a:2c91:561d:2fc3:dfb9 prefixlen 64 deprecated autoconf temporary
	inet6 2406:7400:c6:b10a:3cf6:fe6b:ce69:1b73 prefixlen 64 deprecated autoconf temporary
	inet6 2406:7400:c6:b10a:b8e8:4e1b:7812:260f prefixlen 64 deprecated autoconf temporary
	inet6 2406:7400:c6:b10a:ace5:bc57:5cf6:7218 prefixlen 64 deprecated autoconf temporary
	inet 192.168.0.6 netmask 0xffffff00 broadcast 192.168.0.255
	inet6 2406:7400:c6:b10a:4880:dafe:1df1:4a9e prefixlen 64 autoconf temporary
	nd6 options=201<PERFORMNUD,DAD>
	media: autoselect
	status: active
awdl0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=6460<TSO4,TSO6,CHANNEL_IO,PARTIAL_CSUM,ZEROINVERT_CSUM>
	ether 8a:b4:97:e9:ad:ce
	inet6 fe80::88b4:97ff:fee9:adce%awdl0 prefixlen 64 scopeid 0x10
	nd6 options=201<PERFORMNUD,DAD>
	media: autoselect
	status: active
llw0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
	options=400<CHANNEL_IO>
	ether 8a:b4:97:e9:ad:ce
	inet6 fe80::88b4:97ff:fee9:adce%llw0 prefixlen 64 scopeid 0x11
	nd6 options=201<PERFORMNUD,DAD>
	media: autoselect (none)
utun0: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 1500
	inet6 fe80::93c3:9d8d:cd88:a29d%utun0 prefixlen 64 scopeid 0x12
	nd6 options=201<PERFORMNUD,DAD>
utun1: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 1380
	inet6 fe80::788d:c32:968a:84db%utun1 prefixlen 64 scopeid 0x13
	nd6 options=201<PERFORMNUD,DAD>
utun2: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 2000
	inet6 fe80::410b:4865:c8a2:f3aa%utun2 prefixlen 64 scopeid 0x14
	nd6 options=201<PERFORMNUD,DAD>
utun3: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 1000
	inet6 fe80::ce81:b1c:bd2c:69e%utun3 prefixlen 64 scopeid 0x15
	nd6 options=201<PERFORMNUD,DAD>
utun4: flags=8050<POINTOPOINT,RUNNING,MULTICAST> mtu 1400
	inet6 fe80::50d8:25a5:499c:2e7b%utun4 prefixlen 64 scopeid 0x16
	inet 10.95.64.208 --> 10.95.64.208 netmask 0xffffffff
	nd6 options=201<PERFORMNUD,DAD>
"""

routes_output = """
roopesh@roopesC3R9D5m ~ % netstat -rn
Routing tables

Internet:
Destination        Gateway            Flags               Netif Expire
default            192.168.0.1        UGScg                 en0
10.0.0.1           10.0.0.1           UH                    lo0
10.0.0.2           10.0.0.2           UH                    lo0
127                127.0.0.1          UCS                   lo0
127.0.0.1          127.0.0.1          UH                    lo0
169.254            link#14            UCS                   en0 
169.254.169.254    link#14            UHLSW                 en0  
192.168.0          link#14            UCS                   en0 
192.168.0.1/32     link#14            UCS                   en0 
192.168.0.1        50:3d:d1:7d:5:c2   UHLWIir               en0 
192.168.0.6/32     link#14            UCS                   en0
192.168.0.6        8a:cd:27:87:a4:31  UHLWI                 lo0
192.168.0.8        b0:37:95:b7:76:da  UHLWI                 en0
224.0.0/4          link#14            UmCS                  en0
224.0.0.251        1:0:5e:0:0:fb      UHmLWI                en0
255.255.255.255/32 link#14            UCS                   en0 
"""

# pattern_to_extract_interfaces = r'^*:$'
pattern_to_extract_interfaces = r'^([a-z]+[0-9]+):'
interfaces_obj = {}

for line in interfaces_output.splitlines():
    m = re.match(pattern_to_extract_interfaces, line)
    if m:
        interface_name = m[0]
        interface_name = interface_name[:-1]
        interfaces_obj[interface_name] = 0

for line in routes_output.splitlines():
    routes_list = routes_output.split()
    interface_name = routes_list[3]
    print(interface_name)

# print(interfaces_obj)