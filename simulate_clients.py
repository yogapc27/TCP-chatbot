import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 5000

def simulated_client(name, messages):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print(f"{name} connected.")

    def receive():
        while True:
            try:
                msg = client.recv(1024).decode('utf-8')
                if msg:
                    print(f"[{name} RECEIVED] {msg}")
            except:
                break

    threading.Thread(target=receive, daemon=True).start()

    for msg in messages:
        time.sleep(2)  # wait before sending next message
        full_msg = f"{name}: {msg}"
        client.send(full_msg.encode('utf-8'))
    time.sleep(2)
    client.close()
    print(f"{name} disconnected.")

if __name__ == "__main__":
    clients = [
        ("Client1", ["Hello!", "How are you?", "Goodbye!"]),
        ("Client2", ["Hi there!", "I’m fine.", "See you later!"]),
        ("Client3", ["Hey all!", "Nice chat app!", "Exit now."])
    ]

    # Start multiple simulated clients
    for name, msgs in clients:
        threading.Thread(target=simulated_client, args=(name, msgs)).start()
