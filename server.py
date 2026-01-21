import socket

# Define the server address and port
HOST = '127.0.0.1'  # Localhost (Standard loopback interface address)
PORT = 65432        # Port to listen on (Non-privileged ports are > 1023)

# 1. Create a socket (IPv4, TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Bind the socket to the address and port
server_socket.bind((HOST, PORT))

# 3. Start listening for incoming connections
server_socket.listen()
print(f"Server is listening on {HOST}:{PORT}...")

# 4. Accept a connection (This halts the code until a client connects)
conn, addr = server_socket.accept()

with conn:
    print(f"Connected by: {addr}")
    while True:
        # Receive data from the client (buffer size 1024 bytes)
        data = conn.recv(1024)
        if not data:
            break
        print(f"Received message: {data.decode('utf-8')}")
        
        # Send a reply back to the client
        conn.sendall(b"Hello from Server! I got your message.")