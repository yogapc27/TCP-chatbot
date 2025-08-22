# Simple TCP Chat Application

A beginner-friendly **client-server chat application** built using **Python socket programming**.
This project demonstrates how multiple clients can connect to a server, send messages, and receive messages in real-time. The server also participates in the chat.

---

## 📌 Features

* Client and Server can both **send & receive** messages.
* Supports **multiple clients** (using threads).
* Simple **TCP-based communication**.
* Handles the **“Address already in use”** error gracefully using `SO_REUSEADDR`.
* Easy to run and test on localhost or LAN.

---

## 📂 Project Structure

```
tcp_chat/
│── server.py        # Runs the chat server (handles multiple clients + server chat)
│── client.py        # Runs a chat client (connects to the server)
│── simulate_clients.py # (Optional) Script to auto-simulate multiple clients
│── README.md        # Project explanation
```

---

## ⚙️ Tech Stack

* **Language:** Python 3
* **Libraries:** socket, threading (both are built-in, no installation required)
* **Environment:** Runs in any terminal (Linux, Mac, Windows)

---

## 🌐 Network Mapping (Easy-to-Understand)

Think of it like a **group chat** (WhatsApp/Telegram but in terminal):

* **Server** = Group Admin (host).
* **Clients** = Group Members.
* Everyone types → messages go through the server → everyone receives.


---

## How to Run

### 1. Start the Server

```bash
python3 server.py
```

Output:

```
[SERVER STARTED] Listening on 127.0.0.1:5000
```

### 2. Start Clients (in different terminals)

```bash
python3 client.py
```

Each client connects to the server and can now chat.

---

## 📝 Code Breakdown

### **server.py**

* Creates a TCP socket.
* Uses `SO_REUSEADDR` to prevent the “Address already in use” error.
* Accepts multiple clients with **threads**.
* Can also send messages directly from the server.

Key part:

```python
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Reuse port if stuck
server.bind((HOST, PORT))
```

---

### **client.py**

* Connects to server using IP + Port.
* One thread receives messages continuously.
* Main loop sends messages typed by user.

Key part:

```python
def receive_messages(client):
    while True:
        msg = client.recv(1024).decode('utf-8')
        print(f"\n{msg}\n> ", end="")
```

---

### **simulate\_clients.py** (Optional)

* Automatically connects fake clients.
* Sends sample messages and disconnects.
* Useful for testing multiple clients without opening many terminals.

---

## Common Errors & Fixes

* **OSError: \[Errno 98] Address already in use**

  * Cause: Previous server instance didn’t close properly.
  * Fix: Already solved by `SO_REUSEADDR`.

---

## Learning Outcomes

* Basics of **socket programming** (TCP/IP).
* Understanding **client-server model**.
* Using **threads** to handle multiple clients.
* Real-time communication over a network.

---
