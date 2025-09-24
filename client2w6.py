import socket


def start_client(host="127.0.0.1", port=5556):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))
    print("Connected to Weather Server. Type 'exit' to quit.")
    
    while True:
        city = input("Enter city name: ")
        if city.lower() == "exit":
            break
        client.send(city.encode())
        report = client.recv(1024).decode()
        print("\n--- Weather Report ---")
        print(report)
        print("----------------------\n")
    
    client.close()


if __name__ == "__main__":
    start_client()