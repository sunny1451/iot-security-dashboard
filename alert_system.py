from database import save_alert

def generate_alert(message):

    print(f"[ALERT] {message}")

    save_alert(message)