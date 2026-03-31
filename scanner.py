import socket

target = input("Ingrese la IP a escanear: ")

# Diccionario de puertos comunes
services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS"
}

print(f"\nEscaneando {target}...\n")

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        service = services.get(port, "Desconocido")
        print(f"Puerto abierto: {port} - Servicio: {service}")

    s.close()
