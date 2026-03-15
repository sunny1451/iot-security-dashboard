def calculate_risk(packet_anomalies, open_ports):
    
    risk_score = (packet_anomalies * 20) + (open_ports * 10)

    if risk_score > 70:
        level = "HIGH"
    elif risk_score > 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return risk_score, level
