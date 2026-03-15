from scapy.all import sniff

packets = []

def capture_packet(packet):
    pkt_len = len(packet)
    packets.append(pkt_len)
    print("Packet captured:", pkt_len)

def start_capture():
    sniff(prn=capture_packet, count=20)

if __name__ == "__main__":
    start_capture()
