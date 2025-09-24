import socket


def start_client(host="127.0.0.1", port=5555):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))
    print("Connected to the server. Type 'exit' to quit.")
    
    while True:
        message = input("You: ")
        if message.lower() == "exit":
            break
        client.send(message.encode())  # Send message
        echo = client.recv(1024).decode()  # Receive echo
        print("Echo:", echo)
    
    client.close()


if __name__ == "__main__":
    start_client()