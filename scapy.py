from scapy.all import IP, ICMP

pck = IP(dst="8.8.8.8") / ICMP()
pck.show()
