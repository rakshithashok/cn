import socket
import threading

# Hardcoded weather data
weather_data = {
    "delhi": {"temperature": "32°C", "humidity": "45%", "condition": "Sunny"},
    "mumbai": {"temperature": "28°C", "humidity": "70%", "condition": "Humid"},
    "bangalore": {"temperature": "24°C", "humidity": "55%", "condition": "Cloudy"},
    "chennai": {"temperature": "30°C", "humidity": "65%", "condition": "Rainy"},
}


def handle_client(client_socket, client_address):
    print(f"[+] Connected to {client_address}")
    
    while True:
        try:
            city = client_socket.recv(1024).decode().strip().lower()
            if not city:
                break
            print(f"[{client_address}] Requested weather for: {city}")
            
            if city in weather_data:
                report = (f"Weather in {city.capitalize()}:\n"
                          f"Temperature: {weather_data[city]['temperature']}\n"
                          f"Humidity: {weather_data[city]['humidity']}\n"
                          f"Condition: {weather_data[city]['condition']}")
            else:
                report = f"Sorry, no weather data available for {city}."
            
            client_socket.send(report.encode())
        except ConnectionResetError:
            break
    
    print(f"[-] Connection closed: {client_address}")
    client_socket.close()


def start_server(host="127.0.0.1", port=5556):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)
    print(f"[*] Weather Server running on {host}:{port}")
    
    while True:
        client_socket, client_address = server.accept()
        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address)
        )
        client_thread.start()


if __name__ == "__main__":
    start_server()