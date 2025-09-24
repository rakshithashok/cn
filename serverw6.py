import socket
import threading


# Function to handle each client connection
def handle_client(client_socket, client_address):
    print(f"[+] New connection from {client_address}")
    
    while True:
        try:
            # Receive message from client
            message = client_socket.recv(1024).decode()
            if not message:
                break  # Client closed connection
            print(f"[{client_address}] {message}")
            # Echo the message back to client
            client_socket.send(message.encode())
        except ConnectionResetError:
            break  # Handle client crash/disconnect
    
    print(f"[-] Connection closed: {client_address}")
    client_socket.close()


def start_server(host="127.0.0.1", port=5555):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)
    print(f"[*] Server started on {host}:{port}")
    
    while True:
        client_socket, client_address = server.accept()
        # Create a new thread for each client
        client_thread = threading.Thread(
            target=handle_client, 
            args=(client_socket, client_address)
        )
        client_thread.start()


if __name__ == "__main__":
    start_server()
