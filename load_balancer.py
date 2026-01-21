import socket
import time
import threading # <--- New Library for handling multiple clients at once

LB_HOST = '127.0.0.1'
LB_PORT = 8080

# Define our servers
SERVER_US = ('127.0.0.1', 8001)   # Server 1 (US)
SERVER_ASIA = ('127.0.0.1', 8002) # Server 2 (Asia)

def get_target_server(client_message):
    """
    Decides which server to send data to based on the region (US/ASIA).
    Returns the server address (IP, Port).
    """
    msg_str = client_message.decode('utf-8').upper()
    
    if "US" in msg_str:
        return SERVER_US
    elif "ASIA" in msg_str:
        return SERVER_ASIA
    else:
        return SERVER_ASIA # Default

def handle_client_connection(client_conn, client_addr):
    """
    This function runs inside a separate THREAD for every single user.
    It handles Priority Logic + Forwarding logic.
    """
    print(f"\n[NEW THREAD] Starting to handle client {client_addr}")
    
    try:
        # 1. Receive initial data from client
        client_data = client_conn.recv(1024)
        if not client_data:
            return

        # --- QoS Logic (Priority) ---
        msg_str = client_data.decode('utf-8').upper()
        
        if "VIP" in msg_str:
            print(f"💎 VIP User detected at {client_addr}! No waiting.")
            # No delay for VIPs
        else:
            print(f"👤 Normal User at {client_addr}. Please wait 20 seconds...")
            time.sleep(20) # Simulated delay for normal users
        # ----------------------------

        # 2. Get the correct backend server (US or ASIA)
        backend_host, backend_port = get_target_server(client_data)
        
        # 3. Connect to the backend server
        backend_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        backend_socket.connect((backend_host, backend_port))

        # 4. Send data to backend
        backend_socket.sendall(client_data)

        # 5. Receive reply from backend and send to client
        backend_response = backend_socket.recv(1024)
        client_conn.sendall(backend_response)
        
        # Close the backend connection
        backend_socket.close()

    except Exception as e:
        print(f"Error handling client: {e}")
    finally:
        # Close the client connection when done
        client_conn.close()
        print(f"[THREAD END] Finished client {client_addr}")


def start_load_balancer():
    lb_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    lb_socket.bind((LB_HOST, LB_PORT))
    lb_socket.listen()
    
    print(f"⚖️  Multithreaded Load Balancer running on {LB_HOST}:{LB_PORT}")

    while True:
        # Accept a new connection
        client_conn, client_addr = lb_socket.accept()
        
        # Instead of processing it here, we pass it to a new thread!
        # This prevents blocking other users.
        client_thread = threading.Thread(target=handle_client_connection, args=(client_conn, client_addr))
        
        # Start the thread (This runs in the background)
        client_thread.start()
        
        # Checking how many threads are active
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

if __name__ == "__main__":
    start_load_balancer()