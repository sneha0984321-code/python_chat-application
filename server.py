import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = '127.0.0.1'
PORT = 5555

server.bind((HOST, PORT))
server.listen(1)

print("Server is running...")
print("Waiting for client connection...")

client_socket, client_address = server.accept()

print(f"Connected to client: {client_address}")

def receive_messages():
    while True:
        try:
            message = client_socket.recv(1024).decode()

            if not message:
                break

            print("\nClient:", message)

        except:
            break

    print("\nClient disconnected.")

thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

while True:
    message = input("Server: ")

    if message.lower() == "exit":
        client_socket.send("Server disconnected.".encode())
        break

    client_socket.send(message.encode())

client_socket.close()
server.close()

print("Server closed.")