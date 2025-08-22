import socket
import threading

HOST = '127.0.0.1'
PORT = 5000
clients = []

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    while True:
        try:
            message = conn.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"\n{addr}: {message}\n[You] ", end="")
            broadcast(f"{addr}: {message}", conn)
        except:
            clients.remove(conn)
            conn.close()
            break

def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message.encode('utf-8'))
            except:
                clients.remove(client)

def send_from_server():
    """Allows server to send its own messages."""
    while True:
        message = input("[You] ")
        broadcast(f"Server: {message}", None)

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")

    threading.Thread(target=send_from_server, daemon=True).start()

    while True:
        conn, addr = server.accept()
        clients.append(conn)
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


if __name__ == "__main__":
    start_server()
