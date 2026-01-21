import socket

HOST = '127.0.0.1'
PORT = 8002  # <--- Different Port

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Server 2 is listening on {HOST}:{PORT}...")

while True:
    conn, addr = server_socket.accept()
    with conn:
        print(f"Server 2 Connected by: {addr}")
        data = conn.recv(1024)
        if data:
            print(f"Server 2 received: {data.decode('utf-8')}")
            # Reply saying I am Server 2
            conn.sendall(b"Response from Server 2 (Asia Region)")