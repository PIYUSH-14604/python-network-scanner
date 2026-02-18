# 🛡 Auto LAN Device Scanner  
### ARP-Based WiFi Network Discovery Tool (Kali Linux)

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Kali Linux](https://img.shields.io/badge/Platform-Kali_Linux-black?style=for-the-badge&logo=kalilinux)
![Scapy](https://img.shields.io/badge/Library-Scapy-red?style=for-the-badge)
![Networking](https://img.shields.io/badge/Domain-Network_Security-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Active-success?style=for-the-badge)

---

A lightweight ARP-based network discovery tool built in Python for identifying active devices on a local network.

This project demonstrates practical understanding of:

* Layer 2 networking (ARP protocol)
* Subnet discovery
* MAC address analysis (OUI lookup)
* Local network enumeration

---

## 📌 Overview

This tool performs **Local Network Discovery** using ARP requests and identifies device manufacturers using an offline IEEE OUI database.

In simple terms:

> It detects all active devices connected to your current WiFi network and identifies their hardware vendor.

---

## ⚙️ How It Works

1. Automatically detects your local IP address.
2. Calculates your subnet (e.g., `192.168.1.0/24`).
3. Sends ARP broadcast requests to the entire subnet.
4. Collects responses from active devices.
5. Extracts:

   * IP Address
   * MAC Address
   * Vendor (from offline OUI database)

---

## ✨ Features

* ✅ Automatic subnet detection
* ✅ ARP-based network scanning
* ✅ Offline MAC vendor lookup (no API required)
* ✅ Works without internet access
* ✅ Lightweight and fast
* ✅ Linux-based (tested on Kali Linux)

---

## 🖥 Example Output

```
Your IP: 192.168.1.25
Scanning Network: 192.168.1.0/24

IP Address       MAC Address           Vendor
------------------------------------------------------------
192.168.1.1      34:AB:37:XX:XX:XX     TP-Link Technologies
192.168.1.5      84:38:35:XX:XX:XX     Apple Inc.
192.168.1.8      60:45:CB:XX:XX:XX     Xiaomi Communications

Scan Complete. 3 device(s) found.
```

---

## 🛠 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/python-network-scanner.git
cd python-network-scanner
```

### 2️⃣ Install dependencies

```bash
pip install scapy
```

Make sure IEEE OUI database is installed:

```bash
sudo apt install ieee-data
```

---

## ▶️ Usage

Run with root privileges (required for ARP scanning):

```bash
sudo python3 network_scanner.py
```

---

## 📚 Technologies Used

* Python 3
* Scapy (Packet crafting & ARP scanning)
* IEEE OUI database
* Linux networking tools

---

## 🔐 Legal & Ethical Notice

This tool is intended for:

* Educational purposes
* Personal network auditing
* Authorized security testing

⚠ Do NOT use this tool on networks you do not own or do not have permission to test.

Unauthorized network scanning may violate local laws.

---

## 🎯 Learning Outcomes

This project demonstrates:

* Understanding of ARP (Address Resolution Protocol)
* Network broadcast communication
* Subnet calculation
* MAC address structure (OUI)
* Local network enumeration techniques

These concepts are foundational in:

* Ethical Hacking
* Penetration Testing
* SOC Analysis
* Internal Network Audits

---

## 🚀 Future Improvements

Planned enhancements:

* Hostname detection
* Port scanning integration
* CSV export support
* Multithreaded scanning
* Colored terminal output
* OS fingerprinting (TTL analysis)

---

## 👨‍💻 Author

Piyush
Cybersecurity Enthusiast | Ethical Hacking Learner

---
