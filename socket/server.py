import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
local_host = "127.0.0.1"
local_port = 8000
s.bind((local_host, local_port))
print(f'Socket creata e associata a {local_host}:{local_port}')
s.listen(10)
print('Socket in ascolto')
print('Attesa ...')

conn, addr = s.accept()
ip_remote = addr[0]
port_remote = str(addr[1])
print(f'Connessione da {ip_remote}:{port_remote}')

while True:
    data = conn.recv(4096)
    if not data:
        break
    msg = data.decode().strip()
    if msg == 'exit':
        break
    if msg == '^C':
        break
    print(f"Client: {msg}")

    risp = input('>> ').strip()
    conn.sendall(risp.encode())
    if risp == 'exit':
        break
conn.close()
s.close()