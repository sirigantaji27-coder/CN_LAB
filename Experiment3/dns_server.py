
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("127.0.0.1", 12345))

print("DNS Server is running...")

dns_records = {
    "google.com": "142.250.190.14",
    "youtube.com": "142.250.190.46",
    "facebook.com": "157.240.241.35"
}

while True:
    domain, client_address = server.recvfrom(1024)

    domain = domain.decode()

    print("Received request for:", domain)

    ip = dns_records.get(domain, "Domain Not Found")

    server.sendto(ip.encode(), client_address)
