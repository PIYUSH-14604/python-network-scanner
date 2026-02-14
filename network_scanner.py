#!/usr/bin/env python3

import socket
import struct
import requests
from scapy.all import ARP, Ether, srp

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip

def get_network_range(ip):
    return ip.rsplit('.', 1)[0] + ".0/24"

def get_mac_vendor(mac):
    try:
        response = requests.get(f"https://api.macvendors.com/{mac}", timeout=3)
        if response.status_code == 200:
            return response.text
        else:
            return "Unknown Vendor"
    except:
        return "Lookup Failed"

def scan_network(network):
    arp = ARP(pdst=network)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether/arp

    result = srp(packet, timeout=2, verbose=False)[0]

    devices = []

    for sent, received in result:
        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc,
            "vendor": get_mac_vendor(received.hwsrc)
        })

    return devices

if __name__ == "__main__":
    local_ip = get_local_ip()
    network = get_network_range(local_ip)

    print(f"\nYour IP: {local_ip}")
    print(f"Scanning Network: {network}\n")

    devices = scan_network(network)

    print("IP Address\t\tMAC Address\t\t\tVendor")
    print("-" * 70)

    for device in devices:
        print(f"{device['ip']}\t{device['mac']}\t{device['vendor']}")
