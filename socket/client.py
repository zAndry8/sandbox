import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
remote_ip = '127.0.0.1'
remote_port = 8000
s.connect((remote_ip, remote_port))
print(f"Connesso al server {remote_ip}:{remote_port}")

while True:
    msg = input('>> ').strip()
    s.sendall(msg.encode())
    if msg == 'exit':
        break
    if msg == '^C':
        break

    data = s.recv(4096)
    if not data:
        break
    risp = data.decode().strip()
    if risp == 'exit':
        break
    print(f"Server: {risp}")
s.close()