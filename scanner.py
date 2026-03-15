import nmap

def scan_network(network="192.168.1.0/24"):
    scanner = nmap.PortScanner()
    scanner.scan(hosts=network, arguments='-sn')

    devices = []

    for host in scanner.all_hosts():
        devices.append({
            "ip": host,
            "status": scanner[host].state()
        })

    return devices


if __name__ == "__main__":
    devices = scan_network()
    print("Devices Found:")
    for d in devices:
        print(d)
