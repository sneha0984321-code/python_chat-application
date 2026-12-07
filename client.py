import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = '127.0.0.1'
PORT = 5555

client.connect((HOST, PORT))

print("Connected to server!")
print("You can start chatting.")
print("Type 'exit' to disconnect.")

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            print("\nServer:", message)

        except:
            break

    print("\nServer disconnected.")

thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

while True:
    message = input("Client: ")

    if message.lower() == "exit":
        break

    client.send(message.encode())

client.close()

print("Client disconnected.")