from scanner import scan_network
from packet_capture import packets, start_capture
from anomaly_ml import detect_anomaly
from database import store_alert

print("Scanning network...")
devices = scan_network()

print("Devices:", devices)

print("Capturing packets...")
start_capture()

print("Analyzing traffic...")

anomalies = detect_anomaly(packets)

if anomalies:
    for a in anomalies:
        msg = f"Anomaly detected packet size {a}"
        print(msg)
        store_alert(msg)
else:
    print("No threats detected")
