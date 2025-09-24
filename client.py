import socket
import threading
import sys
# Client setup
HOST = '127.0.0.1'
PORT = 5000
def receive_messages(sock):
while True:
try:
data = sock.recv(1024)
if data:
sys.stdout.write("\n" + data.decode('utf-8') + "\n>> ")
sys.stdout.flush()
else:
break
except:
print("Disconnected from server.")
break
def send_messages(sock):
while True:
# Change this line
message = input(">> ") # Use input() instead of raw_input()
try:
sock.send(message.encode('utf-8'))
except:
print("Failed to send message.")
break
def main():
try:
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((HOST, PORT))
print("Connected to server on %s:%s" % (HOST, PORT))
# Threads for receiving and sending
receive_thread = threading.Thread(target=receive_messages, args=(sock,))
receive_thread.daemon = True
receive_thread.start()
send_thread = threading.Thread(target=send_messages, args=(sock,))
send_thread.daemon = True
send_thread.start()
# Keep the main thread alive
while True:
pass
except Exception as e:
print("Could not connect to server:", e)
sys.exit(1)
if __name__ == "__main__":
main()
