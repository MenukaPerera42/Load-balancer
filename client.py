import socket

# The server's address and port we want to connect to
HOST = '127.0.0.1'
PORT = 8080 # Connect to Load Balancer's port

# 1. Create a socket (IPv4, TCP)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Connect to the server
print("Connecting to server...")
client_socket.connect((HOST, PORT))

# 3. Send a message (Must be encoded to bytes)
message = "Hello! I am a Normal from Asia."
client_socket.sendall(message.encode('utf-8'))

# 4. Receive the server's reply
data = client_socket.recv(1024)

print(f"Server replied: {data.decode('utf-8')}")

# 5. Close the connection
client_socket.close()  