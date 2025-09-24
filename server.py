import socket
import threading
import sys
# Server setup
HOST = '127.0.0.1'
PORT = 5000
clients = []
def broadcast(message, sender_socket):
for client in clients:
if client != sender_socket:
try:
client.send(message)
except:
# If a client fails, remove it
client.close()
clients.remove(client)
def handle_client(client_socket, address):
print("New connection from %s:%s" % (address[0], address[1]))
clients.append(client_socket)
while True:
try:
message = client_socket.recv(1024)
if message:
print("Received from client %s:%s: %s" % (address[0], address[1], message.strip()))
broadcast(message, client_socket)
else:
# Client disconnected
client_socket.close()
clients.remove(client_socket)
print("Client %s:%s disconnected." % (address[0], address[1]))
break
except:
client_socket.close()
clients.remove(client_socket)
break
def main():
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)
print("Server started on %s:%s" % (HOST, PORT))
while True:
client_socket, address = server.accept()
thread = threading.Thread(target=handle_client, args=(client_socket, address))
thread.daemon = True
thread.start()
if __name__ == "__main__":
main()
