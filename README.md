# ARPANET

![Arpanet](/assets/Arpanet.png "Arpanet")

**Simple Network Multitool made in Python**


ARPANET is a lightweight network multitool written in Python. It provides useful tools for network diagnostics, IP lookup, DNS resolution, domain information and local network discovery.

Currently designed for **Windows 10/11**.

---

## Features

### IP & Network
- What's My IP?
- IP Lookup
- IP Reputation
- IP Pinger
- Traceroute
- Network Scanner
- TCP Ports Scanner

### DNS & Domain
- DNS Resolver
- Domain Reputation
- Reverse DNS Lookup
- Clear DNS Cache
- WHOIS Lookup
- What's My DNS Server?

### MAC & Local Network
- MAC Address Lookup
- What's My MAC?
- ARP Table Lookup

### Web & System
- HTTP Headers Lookup
- IP Configuration

---

## Preview

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                              ARPANET MODULES                                 ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  [1] IP & NETWORK                                                            ║
║──────────────────────────────────────────────────────────────────────────────║
║   1. What's my IP ?              2. IP Lookup                                ║
║   3. IP Reputation               4. IP Pinger                                ║
║   5. Traceroute                  6. Network Scanner                          ║
║   7. TCP Ports Scanner                                                       ║
║                                                                              ║
║  [2] DNS & DOMAIN                                                            ║
║──────────────────────────────────────────────────────────────────────────────║
║   8. DNS Resolver                9. Domain Reputation                        ║
║  10. Reverse DNS Lookup         11. Clear DNS Cache                          ║
║  12. WHOIS Lookup               13. What's my DNS Server ?                   ║
║                                                                              ║
║  [3] MAC & LOCAL NETWORK                                                     ║
║──────────────────────────────────────────────────────────────────────────────║
║  14. MAC Lookup                 15. What's my MAC ?                          ║
║  16. ARP Table Lookup                                                        ║
║                                                                              ║
║  [4] WEB & SYSTEM                                                            ║
║──────────────────────────────────────────────────────────────────────────────║
║  17. HTTP Headers Lookup        18. IP Config                                ║
║                                                                              ║
║  [0] Exit                                                                    ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

---

## Requirements

- Windows 10/11
- Python 3.10 or newer
- Internet connection for online lookup features

## Installation

### 1. Install Python

Download Python from the official website:

https://www.python.org/downloads/

Make sure to enable **Add Python to PATH** during installation.

### 2. Clone the repository

```bash
git clone https://github.com/vynzx/Arpanet.git
cd Arpanet
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Launch ARPANET

```bash
py Arpanet.py
```

---

## Dependencies

ARPANET uses the following Python libraries:

| Library | Purpose |
|---|---|
| [Colorama](https://pypi.org/project/colorama/) | Terminal colors |
| [Fade](https://pypi.org/project/fade/) | Terminal gradients |
| [Requests](https://pypi.org/project/requests/) | HTTP requests |
| [dnspython](https://pypi.org/project/dnspython/) | DNS operations |
| [python-whois](https://pypi.org/project/python-whois/) | WHOIS lookups |
| [yyds-net-scan](https://pypi.org/project/yyds-net-scan/) | Local network discovery |

---

## Disclaimer

ARPANET is intended for educational purposes and authorized network diagnostics only.

Users are responsible for complying with all applicable laws and regulations when using this software.

The developer is not responsible for any misuse of this software or any damage resulting from unauthorized use.

---

Made with Python 🐍
