import random
import time

print("Simulating network attack...")

while True:

    packet_size = random.randint(500,1500)

    print("Fake packet size:", packet_size)

    time.sleep(1)