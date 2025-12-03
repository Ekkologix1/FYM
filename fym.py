import time
import os
import platform
import datetime


host = "8.8.8.8"

def ping(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = f"ping {param} 1 {host}"
    response = os.popen(command).read()

    if "time=" in response:
        try:

            idx = response.find("time=")
            rtt = float(response[idx+5:].split(" ")[0])
            return rtt
        except:
            return None
    else:
        return None

# Parámetros
tiempos = []
caidas = 0
umbral = 2000  # milisegundos

print("Monitoreando conexión por 1 minuto...\n")
inicio = datetime.datetime.now()

for i in range(12):  # 12 pruebas (cada 5 segundos durante 1 minuto)
    rtt = ping(host)
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")

    if rtt is None or rtt > umbral:
        print(f"[{timestamp}] ❌ Caída detectada - RTT: {rtt}")
        tiempos.append((timestamp, "Caída"))
        caidas += 1
    else:
        print(f"[{timestamp}] ✅ Conexión estable - RTT: {rtt} ms")
        tiempos.append((timestamp, rtt))

    time.sleep(5)

print(f"\nTotal de caídas detectadas: {caidas}")