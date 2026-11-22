
from colorama import Fore as f 
import fade, socket, requests, dns.resolver, whois, os 
from yyds_net_scan import auto_discover


def choice():
    restart = input(f.BLUE + "Do you want to go back to menu ? (Y/n) ")
    if restart.upper() == "Y":
        menu()
    else:
     pass

def whatsmyip():
 try:
  ip = requests.get('https://api64.ipify.org')
  print(f"Your Public IPV4 Address is: {ip.text}")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def iplookup():
 try:
  ip = input (f.GREEN + "IP Address: ")
  lookup = requests.get(f"https://api.ipquery.io/{ip}").json()
  print(f"""
================================
          IP LOOKUP
================================

[IP]
Address       : {lookup.get('ip')}

[NETWORK]
ISP           : {lookup.get('isp', {}).get('isp')}
Organization  : {lookup.get('isp', {}).get('org')}
ASN           : {lookup.get('isp', {}).get('asn')}

[LOCATION]
Country       : {lookup.get('location', {}).get('country')}
City          : {lookup.get('location', {}).get('city')}
Region        : {lookup.get('location', {}).get('state')}
Coordinates   : {lookup.get('location', {}).get('latitude')}, {lookup.get('location', {}).get('longitude')}
Timezone      : {lookup.get('location', {}).get('timezone')}

[SECURITY]
VPN           : {lookup.get('risk', {}).get('is_vpn')}
Proxy         : {lookup.get('risk', {}).get('is_proxy')}
Tor           : {lookup.get('risk', {}).get('is_tor')}
Datacenter    : {lookup.get('risk', {}).get('is_datacenter')}

================================
""")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def ippinger():
 try:
  ip = input (f.GREEN + "IP Address: ")
  count = input(f.GREEN + "Number of pings: ")
  os.system(f'ping -n {count} {ip}')
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def cleardns():
 try:
  cache = dns.resolver.Cache()
  cache.flush()  
  print(f.GREEN + "[+] DNS Cache Cleared. ")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def traceroutee():
 try:
  print(f.RED + "Warning: It can be slow.")
  ip = input (f.GREEN + "IP Address/Domain: ")
  os.system(f'tracert {ip}')
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def dnsresolve():
 try:
  target = input(f.GREEN + "Target: ")
  records = ["A", "AAAA", "MX", "NS", "TXT", "SOA"]
  for record in records:
    answers = dns.resolver.resolve(target, record)
    for answer in answers:
        print(f.GREEN + f"[+] {record}", str(answer))

  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def maclookup():
 try:
  mac = input (f.GREEN + "MAC Address: ")
  lookup = requests.get(f"https://api.maclookup.app/v2/macs/{mac}").json()
  print(f"""
================================
          MAC LOOKUP
================================

[MAC ADDRESS]
Address       : {lookup.get('macPrefix')}
Found         : {lookup.get('found')}
Success       : {lookup.get('success')}

[COMPANY]
Name          : {lookup.get('company')}
Address       : {lookup.get('address')}
Country       : {lookup.get('country')}

[NETWORK RANGE]
Block Start   : {lookup.get('blockStart')}
Block End     : {lookup.get('blockEnd')}
Block Size    : {lookup.get('blockSize')}
Block Type    : {lookup.get('blockType')}

[SECURITY]
Randomized    : {lookup.get('isRand')}
Private       : {lookup.get('isPrivate')}

[DATABASE]
Last Updated  : {lookup.get('updated')}

================================
""")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def networkscan():
 try:
  devices = auto_discover()
  for d in devices:
   print(f"""
        New Device Detected: 
        IP: {d.ip}
        MAC: {d.mac}
        MAC Vendor: {d.vendor}
        Hostname: {d.hostname}
        """)
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def whoislookup():
 try:
  domain = input (f.GREEN + "Domain: ")
  lookup = whois.whois(domain)
  print(f"""
================================
          WHOIS LOOKUP
================================

[DOMAIN]
Name          : {lookup.get('domain_name')}

[REGISTRAR]
Registrar     : {lookup.get('registrar')}
WHOIS Server  : {lookup.get('whois_server')}
Registrar URL : {lookup.get('registrar_url')}

[DATES]
Created       : {lookup.get('creation_date')}
Updated       : {lookup.get('updated_date')}
Expires       : {lookup.get('expiration_date')}

[DNS]
Name Servers  : {lookup.get('name_servers')}
DNSSEC        : {lookup.get('dnssec')}

[STATUS]
Domain Status : {lookup.get('status')}

[CONTACT]
Emails        : {lookup.get('emails')}
Organization  : {lookup.get('org')}
Registrant    : {lookup.get('name')}
Country       : {lookup.get('country')}
City          : {lookup.get('city')}
Address       : {lookup.get('address')}
State         : {lookup.get('state')}
Zip Code      : {lookup.get('zipcode')}

================================
""")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def httpheaders():
 try:
  ip = input (f.GREEN + "URL: ")
  req = requests.get(ip)
  print(f"""
================================
        HTTP HEADERS LOOKUP
================================

[REQUEST]
URL           : {ip}
Status Code   : {req.status_code}
HTTP Version  : {req.raw.version}

[SERVER]
Server        : {req.headers.get('Server')}
Powered By    : {req.headers.get('X-Powered-By')}

[CONTENT]
Content Type  : {req.headers.get('Content-Type')}
Content Length: {req.headers.get('Content-Length')}
Encoding      : {req.headers.get('Content-Encoding')}

[CACHE]
Cache Control: {req.headers.get('Cache-Control')}
ETag          : {req.headers.get('ETag')}
Last Modified : {req.headers.get('Last-Modified')}

[SECURITY]
CSP           : {req.headers.get('Content-Security-Policy')}
HSTS          : {req.headers.get('Strict-Transport-Security')}
X-Frame       : {req.headers.get('X-Frame-Options')}
X-Content     : {req.headers.get('X-Content-Type-Options')}

[CONNECTION]
Connection    : {req.headers.get('Connection')}
Date          : {req.headers.get('Date')}

================================
""")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def portchecker():
 try:
  common_ports = [
    20, 21, 22, 23, 25, 53,
    67, 68, 80, 110, 123, 143,
    161, 443, 445, 465, 587,
    993, 995, 1433, 1521, 3306,
    3389, 5432, 5900, 6379,
    8080, 8443, 27017
]
  print(f.RED + "[!] Warning, only the most commons ports will be scanned. ")
  ip = input (f.GREEN + "IP/Domain: ")
  ip2domain = socket.gethostbyname(ip)
  for port in common_ports:
   s = socket.socket()
   s.settimeout(1)
   if s.connect_ex((ip, port)) == 0:
    print(f.GREEN + "[+] PORT", port)
   s.close()
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def ipconfig():
 try:
  os.system('ipconfig /all')
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def arptable():
 try:
  os.system('arp -a')
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def whatsmymac():
 try:
  os.system('getmac -v')
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def whatsmydns():
 try:
  os.system('ipconfig /all | findstr "DNS."   ')
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def ipreputation():
 try:
  ip = input (f.GREEN + "IP Address: ")
  ipreputation = requests.get(f"https://api.ffraud.com/public/ip/{ip}").json()
  print(f"""
================================
         IP REPUTATION
================================

[IP]
Fraud Score     : {ipreputation.get('fraud_score')}
Risk            : {ipreputation.get('risk')}
Reason          : {ipreputation.get('reason')}
Is Abuser?      : {ipreputation.get('is_abuser')}
Recent Abuse    : {ipreputation.get('recent_abuse')}
Confidence      : {ipreputation.get('confidence')}



    """)
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()

def domainreputation():
 try:
  domain = input (f.GREEN + "Domain: ")
  domainreputation = requests.get(f"https://cytr.io/v1/domain/{domain}").json()
  print(f"""
================================
        DOMAIN REPUTATION
================================

[DOMAIN]
Domain          : {domainreputation.get('domain')}
Listed          : {domainreputation.get('listed')}
Reputation      : {domainreputation.get('reputation')}
Verdict         : {domainreputation.get('verdict')}

================================
""")
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()


def reverselookup():
 try:
  ip = input (f.GREEN + "IP Address: ")
  print(f.GREEN + "[+] REVERSE DNS LOOKUP (IP to Hostname): ", socket.gethostbyaddr(ip)[0])
  choice()
 except Exception as e:
  print(f.RED + str(e))
  menu()



def menu():
    os.system('cls')
    banner = r"""
 ▄▄▄          ██▀███      ██▓███      ▄▄▄          ███▄    █    ▓█████    ▄▄▄█████▓
▒████▄       ▓██ ▒ ██▒   ██░  ██▒   ▒████▄        ██ ▀█   █    ▓█   ▀    ▓  ██▒ ▓▒
██  ▀█▄     ▓██ ░▄█ ▒   ▓██░ ██▓▒   ▒██  ▀█ ██▒   ▒███      ▒ ▓██░ ▒░
░██▄▄▄▄██    ▒██▀▀█▄     ▒██▄█▓▒ ▒   ░██▄▄▄▄██    ▓██▒  ▐▌██▒   ▒▓█  ▄    ░ ▓██▓ ░
 ▓█   ▓██▒   ░██▓ ▒██▒   ▒██▒ ░  ░    ▓█   ▓██▒   ▒██░   ▓██░   ░▒████▒     ▒██▒ ░
 ▒▒   ▓▒█░     ▒▓ ░▒▓░   ▓▒░ ░  ░    ▒▒   ▓▒█░   ▒░   ▒ ▒    ░░ ▒░ ░     ▒ ░░
  ▒   ▒▒ ░     ▒░ ▒░     ▒░           ▒   ▒▒ ░   ░░   ░ ▒░    ░ ░  ░       ░
  ░   ▒        ░░   ░    ░░            ░   ▒         ░   ░ ░       ░        ░
      ░  ░      ░                          ░  ░            ░       ░  ░

Simple Network Multitool made in Python, using APIs, commands and libraries. (Windows Only !)
    """

    print(fade.fire(banner))

    print(fade.fire("""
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
    """))

    module = input(f.RED + "Module: ")

    if module == "1":
        whatsmyip()
    elif module == "2":
        iplookup()
    elif module == "3":
        ipreputation()
    elif module == "4":
        ippinger()
    elif module == "5":
        traceroutee()
    elif module == "6":
        networkscan()
    elif module == "7":
        portchecker()
    elif module == "8":
        dnsresolve()
    elif module == "9":
        domainreputation()
    elif module == "10":
        reverselookup()
    elif module == "11":
        cleardns()
    elif module == "12":
        whoislookup()
    elif module == "13":
        whatsmydns()
    elif module == "14":
        maclookup()
    elif module == "15":
        whatsmymac()
    elif module == "16":
        arptable()
    elif module == "17":
        httpheaders()
    elif module == "18":
        ipconfig()
    elif module == "0":
        exit()
    else:
        menu()

menu()