#!/usr/bin/env python3

import subprocess
import requests
from scapy.all import ARP, Ether, srp

def get_local_ip():
    try:
        # Uses Linux routing table instead of connecting to 8.8.8.8
        result = subprocess.check_output("ip route get 1", shell=True).decode()
        local_ip = result.split("src")[1].split()[0]
        return local_ip
    except:
        print("[-] Could not detect local IP address.")
        return None

def get_network_range(ip):
    return ip.rsplit('.', 1)[0] + ".0/24"

def get_mac_vendor(mac):
    try:
        response = requests.get(f"https://api.macvendors.com/{mac}", timeout=3)
        if response.status_code == 200:
            return response.text.strip()
        else:
            return "Unknown Vendor"
    except:
        return "Lookup Failed"

def scan_network(network):
    arp = ARP(pdst=network)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp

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

    if not local_ip:
        print("[-] Exiting.")
        exit()

    network = get_network_range(local_ip)

    print(f"\nYour IP: {local_ip}")
    print(f"Scanning Network: {network}\n")

    devices = scan_network(network)

    print("IP Address\t\tMAC Address\t\t\tVendor")
    print("-" * 70)

    for device in devices:
        print(f"{device['ip']}\t{device['mac']}\t{device['vendor']}")

