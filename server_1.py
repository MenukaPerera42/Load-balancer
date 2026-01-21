import socket

HOST = '127.0.0.1'
PORT = 8001  # <--- Changed Port

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Server 1 is listening on {HOST}:{PORT}...")

while True: # Keep the server running to accept multiple connections one by one
    conn, addr = server_socket.accept()
    with conn:
        print(f"Server 1 Connected by: {addr}")
        data = conn.recv(1024)
        if data:
            print(f"Server 1 received: {data.decode('utf-8')}")
            # Reply saying I am Server 1
            conn.sendall(b"Response from Server 1 (US Region)")